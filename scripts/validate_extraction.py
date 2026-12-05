"""Verify retained sources and exact excerpts; never load a runtime or a model."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]

def require(ok, message):
    if not ok:raise ValueError(message)

def sha(raw):return hashlib.sha256(raw).hexdigest()

def file(root, relative):
    path=root/relative
    require(not Path(relative).is_absolute() and '..' not in Path(relative).parts,'invalid relative path')
    require(not any(p.is_symlink() for p in (path,*path.parents)),'symlink in extraction')
    require(path.is_file() and path.stat().st_size<=2*1024*1024,'missing or oversized file: '+relative)
    return path.read_bytes()

def document(root, relative):return json.loads(file(root,relative))

def checked(root, relative, checksum, size=None):
    raw=file(root,relative)
    require(sha(raw)==checksum,'content changed: '+relative)
    require(size is None or len(raw)==size,'size changed: '+relative)
    return raw

def git_bytes(source, commit, path):
    require(re.fullmatch('[0-9a-f]{40}',commit) is not None,'invalid source commit')
    require(not Path(path).is_absolute() and '..' not in Path(path).parts,'invalid source path')
    return subprocess.check_output(['git','-C',str(source),'show',commit+':'+path])

def references(package):
    entry=file(package,'SKILL.md').decode('utf8')
    require(entry.startswith('---\n'),'missing Skill frontmatter')
    front=entry.split('---',2)[1]
    require(re.search(r'^name: '+re.escape(package.name)+r'\s*$',front,re.M) is not None,'Skill name mismatch')
    require(re.search(r'^description: .+',front,re.M) is not None,'missing description')
    for target in re.findall(r'\]\(([^)]+)\)',entry):
        if not target.startswith(('http://','https://')):file(package,target)

def verify_authored(package, index, meta):
    require(meta['schema'] == 'panghu.skills.authored-provenance.v1', 'unexpected authored provenance schema')
    require(meta['skill_id'] == index['id'], 'authored Skill identifier mismatch')
    require(meta['version'] == index['version'], 'authored Skill version mismatch')
    require(meta['runtime_connected'] is False and index['runtime_connected'] is False,
            'unverified runtime state')
    references(package)
    frontmatter = file(package, 'SKILL.md').decode('utf8').split('---', 2)[1]
    require(f'\n  version: "{meta["version"]}"\n' in frontmatter, 'entrypoint version mismatch')
    output_paths = {row['path'] for row in meta['outputs']}
    require(len(output_paths) == len(meta['outputs']) and 'SKILL.md' in output_paths
            and 'provenance.json' not in output_paths, 'invalid authored Skill outputs')
    expected = {f'{index["path"]}/{path}' for path in output_paths | {'provenance.json'}}
    require({row['path'] for row in index['files']} == expected, 'authored Skill catalog files mismatch')
    for row in meta['outputs']:
        checked(package, row['path'], row['sha256'], row['bytes'])
    for row in index['files']:
        checked(ROOT, row['path'], row['sha256'], row['bytes'])
    return dict(id=package.name, version=meta['version'], content_origin='authored', runtime_connected=False)


def verify(package, index, source=None):
    meta=document(package,'provenance.json')
    if index.get('content_origin') == 'authored':
        return verify_authored(package, index, meta)
    commit=index['source_commit']
    require(meta['source_commit']==commit and meta['runtime_connected'] is False,'unverified runtime state')
    references(package)
    count=0
    if meta['schema']=='panghu.evaluation-skill-provenance.v1':
        sources={row['source_path']:row for row in meta['sources']}
        for row in sources.values():
            original=checked(ROOT,row['snapshot_path'],row['snapshot_sha256'],row['source_bytes'])
            require(sha(original)==row['source_sha256'],'source identity mismatch')
            if source is not None:require(git_bytes(source,commit,row['source_path'])==original,'Git source mismatch')
        pieces=[]
        for row in meta['selections']:
            require(row['source_path'] in sources,'missing source snapshot')
            source_row=sources[row['source_path']]
            require(row['snapshot_path']==source_row['snapshot_path']
                and row['source_sha256']==source_row['source_sha256'],'excerpt source binding changed')
            original=checked(ROOT,row['snapshot_path'],row['source_sha256'])
            selector=row['selector']
            if selector['kind']=='ast-constant':
                candidates=[node for node in ast.walk(ast.parse(original.decode('utf8')))
                    if isinstance(node,ast.Constant) and type(node.value) is str
                    and node.lineno==selector['lineno'] and node.end_lineno==selector['end_lineno']
                    and sha(node.value.encode())==selector['literal_value_sha256']]
                require(len(candidates)==1,'ambiguous or changed Python literal')
                original=candidates[0].value.encode()
            else:require(selector['kind']=='utf8-substring','unsupported source selector')
            start,end=selector['start_byte'],selector['end_byte']
            require(type(start) is int and type(end) is int and 0<=start<end<=len(original),'invalid excerpt range')
            piece=original[start:end]
            require(sha(piece)==row['exported_sha256'] and len(piece)==row['exported_bytes'],'changed excerpt')
            output=file(package,row['exported_path'])
            require(output[row['exported_start_byte']:row['exported_end_byte']]==piece,'excerpt position mismatch')
            pieces.append(piece);count+=1
        guidance=meta['guidance']
        output=checked(package,guidance['path'],guidance['sha256'],guidance['bytes'])
        extracted = guidance['separator_utf8'].encode().join(pieces) + guidance['trailing_utf8'].encode()
        addition = guidance.get('authored_addition')
        if addition is None:
            require(output == extracted, 'guidance differs from original excerpts')
        else:
            require(addition['start_byte'] == len(extracted) and output.startswith(extracted),
                    'authored guidance shifted the original excerpts')
            suffix = output[len(extracted):]
            require(len(suffix) == addition['bytes'] and sha(suffix) == addition['sha256'] and addition['origin'],
                    'authored guidance provenance mismatch')
        checked(package,meta['entrypoint']['path'],meta['entrypoint']['sha256'])
    elif meta['schema']=='panghu.skills.extraction-provenance.v1':
        require(not meta['published'] and not meta['admitted'] and not meta['evaluation_standard_changed'],
                'unexpected publication or standard change')
        sources={}
        for row in meta['audit_baselines']:
            raw=checked(ROOT,row['baseline_path'],row['sha256'],row['bytes'])
            if 'source_path' in row:
                sources[row['source_path']]=raw
                if source is not None:require(git_bytes(source,commit,row['source_path'])==raw,'Git source mismatch')
        require(meta['source_path'] in sources and sha(sources[meta['source_path']])==meta['source_sha256'],
                'procedure source identity changed')
        pieces=[]
        for row in meta['selected_segments']:
            require(row['source_path'] in sources,'missing original procedure')
            raw=sources[row['source_path']]
            start,end=row['source_byte_start'],row['source_byte_end_exclusive']
            require(type(start) is int and type(end) is int and 0<=start<end<=len(raw),'invalid excerpt range')
            piece=raw[start:end]
            require(sha(piece)==row['sha256'] and len(piece)==row['bytes'],'changed excerpt')
            pieces.append(piece);count+=1
        require(file(package,'references/guidance.md')==b'\n\n'.join(pieces)+b'\n','guidance differs from excerpts')
        for row in meta['outputs']:checked(package,row['path'],row['sha256'],row['bytes'])
        if source is not None:
            require(sha(git_bytes(source,commit,meta['source_profile_path']))==meta['source_profile_git_sha256'],
                    'profile Git identity changed')
    else:raise ValueError('unknown provenance schema')
    for row in index['files']:checked(ROOT,row['path'],row['sha256'],row['bytes'])
    return dict(id=package.name,original_excerpts=count,runtime_connected=False)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-repo',type=Path,help='verify originals against the recorded Git commit')
    args=parser.parse_args();catalog=document(ROOT,'catalog.json')
    require(catalog['runtime_connected'] is False, 'unexpected catalog state')
    skill_ids = [index['id'] for index in catalog['skills']]
    require(len(skill_ids) == len(set(skill_ids)), 'duplicate catalog Skill')
    require(sum('source_commit' in index for index in catalog['skills']) == 5, 'unexpected extraction count')
    for row in catalog['baseline_files']:checked(ROOT,row['path'],row['sha256'],row['bytes'])
    audio=document(ROOT,'baselines/production/audio-and-synchronization-scope.json')
    require(audio['llm_audio_review_exists'] is False and audio['audio_guidance_skill_created'] is False,
            'unverified audio evaluation capability')
    if args.source_repo is not None:
        for row in audio['existing_framework_checks']:
            require(sha(git_bytes(args.source_repo,audio['source_commit'],row['source_path']))==row['source_git_sha256'],
                    'audio framework source changed')
    results=[]
    for index in catalog['skills']:
        package=ROOT/index['path']
        require(package.name==index['id'],'catalog Skill mismatch')
        results.append(verify(package,index,args.source_repo))
    print(json.dumps(dict(status='passed',skills=results,model_requests=0,
        verification_scope='original_excerpts_and_authored_skill_files'),sort_keys=True))

if __name__=='__main__':main()

"""Build a clean portable release from Build/. No account settings or runtime logs are copied.

The package is tidy: its top folder holds only `VibeSkuffle.exe` and `VibeSkuffle.Manager.exe`; everything else (the program files,
Mugetsu, plugins, the readme, the update manifest) is in a folder called `source`. The two top-level exes are the normal ones with the
path of the program they start rewritten to `source/VibeSkuffle.dll` (the apphost's own relative-path field), so the program itself runs
exactly as before, from `source`, and its updater keeps working inside that folder."""
import argparse, hashlib, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path
from importlib import import_module

application_file = import_module("make-update-manifest").application_file
verify_streamer_identity = import_module("check-streamer-identity").verify_streamer_identity

def write_launcher(apphost: Path, target: Path, relative_dll: str):
    """Copy a built apphost and rewrite the relative path of the .NET program it starts (a 1024 byte field right after the name)."""
    data=bytearray(apphost.read_bytes())
    name=apphost.stem+'.dll'
    marker=name.encode('utf-8')+b'\0'
    at=data.find(marker)
    if at<0 or data.count(marker)!=1: raise RuntimeError('Could not find the program path inside '+apphost.name)
    new=relative_dll.encode('utf-8')
    if len(new)>1000: raise RuntimeError('Program path too long')
    if any(data[at+len(marker):at+1024]): raise RuntimeError('Unexpected data after the program path in '+apphost.name)
    data[at:at+1024]=new+bytes(1024-len(new))
    target.write_bytes(bytes(data))

def verify_no_local_profile_paths(directory: Path):
    if sys.platform != 'win32':
        return
    profile = str(Path.home()).lower()
    if len(profile) <= 3:
        return
    signatures = tuple(
        path.encode(encoding)
        for path in {profile, profile.replace('\\', '/')}
        for encoding in ('utf-8', 'utf-16le')
    )
    for file in directory.rglob('*'):
        if file.is_file():
            contents = file.read_bytes().lower()
            if any(signature in contents for signature in signatures):
                raise RuntimeError(f'Local profile path in staged release file: {file.relative_to(directory)}')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('version')
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--templates',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--client-source',type=Path)
    parser.add_argument('--build',type=Path)
    parser.add_argument('--mugetsu-source',type=Path)
    args=parser.parse_args()
    if not re.fullmatch(r'v\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?',args.version): parser.error('Invalid release version')
    root=args.root.resolve()
    client=args.client_source or root/'VibeSkua'
    build=args.build or client/'Build'
    mugetsu=args.mugetsu_source or root/'mugetsu'
    templates=args.templates or root/'release-template'
    package_name=f'VibeSkuffle-{args.version}-win-x64'; outer=root/'out/release-staging'/package_name; stage=outer/'source'
    if outer.exists(): raise SystemExit('Staging folder already exists: '+str(outer))
    stage.mkdir(parents=True)
    def copy(source,relative):
        target=stage/relative; target.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(source,target)
    names=['VibeSkuffle.exe','VibeSkuffle.dll','VibeSkuffle.deps.json','VibeSkuffle.runtimeconfig.json',
           'VibeSkuffle.Manager.exe','VibeSkuffle.Manager.dll','VibeSkuffle.Manager.runtimeconfig.json',
           'VibeSkuffle.Manager.deps.json','Velopack.dll','skua.swf','use-ruffle.txt','client-update.ps1',
           'AdvancedSkills.json','QuestData.json','ScriptDates.json']
    for name in names:
        folder='Skua.Manager.Avalonia/bin/Release/net10.0' if name.startswith('VibeSkuffle.Manager') or name=='client-update.ps1' else 'Skua.App.Avalonia/bin/Release/net10.0-windows'
        fresh=client/folder/name
        source=build/name if (build/name).is_file() else fresh
        if source.is_file(): copy(source,name)
    for folder,extensions in [('Assemblies',{'.dll','.xml','.cs'}),('FFDec',{'.bat','.jar','.txt','.md','.license'})]:
        for file in (build/folder).rglob('*'):
            if file.is_file() and (file.suffix.lower() in extensions or (folder=='FFDec' and application_file(file.relative_to(build).as_posix()))):
                source=file
                if folder=='Assemblies':
                    relative=file.relative_to(build/folder)
                    for bin_folder in ['Skua.App.Avalonia/bin/Release/net10.0-windows','Skua.Manager.Avalonia/bin/Release/net10.0']:
                        fresh=client/bin_folder/relative
                        if fresh.is_file(): source=fresh; break
                copy(source,file.relative_to(build))
    # Include newly added dependencies even when the local Build folder predates them.
    for bin_folder in ['Skua.Manager.Avalonia/bin/Release/net10.0','Skua.App.Avalonia/bin/Release/net10.0-windows']:
        for file in (client/bin_folder).glob('*.dll'):
            if file.name not in ('VibeSkuffle.dll','VibeSkuffle.Manager.dll'):
                copy(file,Path('Assemblies')/file.name)
    for name,project in [('ButlerV5.dll','Skua.Plugin.ButlerV5'),('Skua.Plugin.DailyTracker.dll','Skua.Plugin.DailyTracker'),('Skua.Plugin.Cosmetics.dll','Skua.Plugin.Cosmetics'),('Skua.Plugin.Omniscope.dll','Skua.Plugin.Omniscope')]:
        fresh=client/project/'bin/Release/net10.0'/name
        copy(fresh if fresh.is_file() else build/'plugins'/name,Path('plugins')/name)
    copy(build/'ruffle/Mugetsu.exe','ruffle/Mugetsu.exe')
    for file in (build/'ruffle/LICENSES').rglob('*'):
        if file.is_file(): copy(file,file.relative_to(build))
    copy(build/'ruffle/THIRD-PARTY-NOTICES.txt','ruffle/THIRD-PARTY-NOTICES.txt')
    copy(mugetsu/'LICENSE','ruffle/LICENSE-GPL-3.0.txt')
    for name in ('skua.patch', 'vibeskua-ruffle.patch'):
        copy(root/'patches'/name,Path('SOURCE')/name)
    copy(root/'upstream-base.txt','SOURCE/upstream-base.txt')
    verify_streamer_identity(client, stage/'Assemblies/Skua.Core.dll')
    (stage/'SOURCE/mugetsu-base.txt').write_text(
        'Mugetsu v2.0.3\n986bb349a1c403b3fa6c09f0613f329b1478c5af\n'
        'https://github.com/mugetsu-aqw/mugetsu/releases/tag/v2.0.3\n',encoding='utf-8')
    for source,target in [('README.txt','README.txt'),('LICENSES-VibeSkuffle.txt','LICENSES-VibeSkuffle.txt'),('ruffle-README.txt','ruffle/README.txt')]:
        text=(templates/source).read_text(encoding='utf-8').replace('__REPO__','Aeoniian/VibeSkuffle').replace('v1.0.0-beta',args.version)
        (stage/target).write_text(text,encoding='utf-8',newline='\r\n')
    (stage/'ruffle-options.txt').write_text('# Automatic graphics. Set a default in Manager or an override in a game window.\n',encoding='utf-8')
    base_info=(root/'upstream-base.txt').read_text().splitlines()
    upstream_version=base_info[0]
    base=base_info[1]
    patch_hash=hashlib.sha256((root/'patches/vibeskua-ruffle.patch').read_bytes()).hexdigest()
    (stage/'build-info.txt').write_text(f'VibeSkuffle {args.version}\n{upstream_version} · upstream {base}\nMugetsu 2.0.3 with VibeSkuffle bridge\nFork patch SHA256 {patch_hash}\n',encoding='utf-8')
    subprocess.run([sys.executable,str(root/'scripts/make-update-manifest.py'),str(stage),args.version],check=True)
    manifest=json.loads((stage/'vibeskuffle-update.json').read_text())
    for required in ['VibeSkuffle.exe','VibeSkuffle.Manager.exe','ruffle/Mugetsu.exe','plugins/ButlerV5.dll','plugins/Skua.Plugin.DailyTracker.dll','plugins/Skua.Plugin.Cosmetics.dll','plugins/Skua.Plugin.Omniscope.dll','FFDec/Runtime/bin/java.exe','client-update.ps1']:
        if required not in manifest['Files']: raise RuntimeError('Missing release application file: '+required)
    # The two exes at the top: the normal apphosts, pointed at the program in source/.
    for exe,dll in [('VibeSkuffle.exe','VibeSkuffle.dll'),('VibeSkuffle.Manager.exe','VibeSkuffle.Manager.dll')]:
        write_launcher(stage/exe,outer/exe,'source/'+dll)
    verify_no_local_profile_paths(outer)
    output=args.output or root/'out/releases'; output.mkdir(parents=True,exist_ok=True)
    archive=output/(package_name+'.zip')
    if archive.exists(): raise SystemExit('Archive already exists: '+str(archive))
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as package:
        for file in sorted(outer.rglob('*')):
            if file.is_file(): package.write(file,Path(package_name)/file.relative_to(outer))
    digest=hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum=output/(package_name+'.zip.sha256'); checksum.write_text(f'{digest}  {archive.name}\n',encoding='ascii')
    print(json.dumps({'archive':str(archive),'sha256':digest,'bytes':archive.stat().st_size,'application_files':len(manifest['Files'])},indent=2))

if __name__=='__main__': main()

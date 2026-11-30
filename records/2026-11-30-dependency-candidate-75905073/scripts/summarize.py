import json,sys
for d in json.load(open(sys.argv[1])):
    st=d.get('step')
    if st in ('desktop','region'): print(st, d['pixelCompare'], 'clipEqLink=',d['clipboard'].get('clipEqualsLink'), 'linkMatch=',[r['match'] for r in d['linkFetch']['results']], 'op=',d['capture'].get('op'))
    elif st=='openlink': print(st, {k:d.get(k) for k in ('opened','route','residentAlive','residentResponsive','newBrowserPids','error')})
    elif st=='tray_quit': print(st, {k:d.get(k) for k in ('exitedAfterSecs','hung','leftover','socketGone')})
    elif st=='tray': print(st, 'ours=',bool(d.get('ours')), 'host=',d.get('hostRegistered'), 'rows=',len(d.get('diagVisibleRows',[])), 'dbusLabels=',len(d.get('dbusmenuLabels',[])))
    elif st=='tray_capture_region': print(st, d['result'].get('trayClicked'), (d['result'].get('rec') or {}).get('phase'), d['pixelCompare'])
    elif st=='delete': print(st, {k:(d.get(k) if k not in ('itemStates','presentBefore','absentAfter') else (len(d[k]), all(x for x in d[k]) if k!='itemStates' else sorted(set(d[k])))) for k in ('deleted','state','itemStates','presentBefore','absentAfter','publicLinkAfter','_error') if k in d})
    elif st=='clipupload': print(st, d.get('op'), d.get('linkStatus'), 'pixelsIdentical=',d.get('pixelsIdenticalToInput'), d.get('_error'))
    elif st=='ocr_row':
        r=d['result']; c=d.get('pixelCheck') or {}
        print(st, 'copyText=',r.get('copyText',{}).get('equalNormalized'), 'textTool=',r.get('textTool',{}).get('equalNormalized'), 'quickRedact counts=',r.get('quickRedact',{}).get('applied',{}).get('counts'), 'secretsCovered=',c.get('secretsCovered'), c.get('secretWords'), 'decoysUntouched=',c.get('decoysUntouched'), c.get('decoyWords'), 'shapeBlack=',c.get('shapesSolidBlack'), r.get('_error'))
    elif st in ('record_moving','record_still'): print(st, {k:d.get(k) for k in ('export','bytes','motionRaw','_error')}, [(x.get('codec_name'),x.get('width'),x.get('height'),x.get('nb_frames'),x.get('duration')) for x in (d.get('ffprobe') or {}).get('streams',[])])
    elif st=='history_open': print(st, {k:d.get(k) for k in ('launcherRc','total','rows','layout','_error')})
    elif st=='history_list': print(st, d.get('count'))
    elif st in ('copylink','copyimage'): print(st, d.get('equal'), d.get('pixelsIdenticalToOriginal'), d.get('_error'))
    elif st=='diag': print(st, d['build']['gitTree'], 'qt', d['qt'], 'tray', d['trayAvailable'])
    else: print(st, {k:v for k,v in d.items() if k!='step'})

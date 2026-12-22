"""Update Markdown navigation, the citation export, and the self-contained site."""
import base64
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = json.loads((ROOT / 'catalog/library.json').read_text(encoding='utf-8-sig'))
G = {g['id']: g for g in LIB['groups']}
P = {p['id']: p for p in LIB['papers']}
BLOB = 'https://github.com/' + LIB['repo'] + '/blob/' + LIB['branch'] + '/'
TITLE = ('Foundation-Model-Enabled Antarctic Subglacial Observation from Radio-echo '
         'Sounding Data: A Review and Roadmap')
TYPES = [('papers','Papers','papers'), ('data','Datasets','datasets'), ('code','Code','code')]
FENCES = chr(96) * 3
END = '<!-- end of reading notes -->'


def read(file):
    return (ROOT / file).read_text(encoding='utf-8-sig')


def write(file, text):
    path = ROOT / file
    path.parent.mkdir(parents=True, exist_ok=True)
    content = (text.rstrip() + '\n').encode('utf-8')
    if not path.exists() or path.read_bytes() != content:
        path.write_bytes(content)


def link(title, target):
    return f"[{title.replace('|', '&#124;')}]({target})"


def listed(kind, gid):
    items = [v for v in LIB[kind] if v['group'] == gid]
    if kind == 'papers':
        items.sort(key=lambda p: (-p['year'], p['author'], p['title']))
    return items


def target(gid, kind='papers', prefix=''):
    folder = dict((k, f) for k, _, f in TYPES)[kind]
    return prefix + folder + '/' + G[gid]['folder'] + '/README.md'


def section(g):
    return '§' + g['sec'] + ' · Table ' + g['tab'] if g['id'] != 'm' else '§II & §IV · Table VII'


def archive(p, prefix=''):
    return prefix + f"guide/records.md#record-{p['id']:02d}" if p.get('old') else ''


def source_index():
    """Map the original filenames to the current notes without depending on old Git history."""
    records = sorted([p for p in list(P.values()) + LIB['alternates'] if p.get('old')],
                     key=lambda r: r['id'])
    assert len(records) == len({r['id'] for r in records})
    lines = [nav('../'), '# Original reading records',
             'The first collection contained 70 records for 67 distinct works. Three files described papers already in the collection. Each entry below links to the indexed reading note and the publication. The alternate entries also link to the earlier copy.',
             '原始目录有 70 条记录，去重后为 67 篇论文。每条记录均可跳转至对应文献笔记和出版页面。三个重复条目另保留早期版本。',
             '  ·  '.join(link(f"{i:02d}–{min(i+9, len(records)-1):02d}",f"#record-{i:02d}") for i in range(0,len(records),10))]
    for r in records:
        p = P[r.get('to',r['id'])]
        links = [link('Reading note', '../'+p['file']), link('Publication',p['url'])]
        if 'to' in r:
            links.append(link('Alternate file','../'+r['file']))
        lines.extend([f"### Record {r['id']:02d}", '**'+r['originalTitle']+'**',
                      p['author']+' · '+str(p['year'])+' · '+p['doi'],
                      '  ·  '.join(links),
                      '<details><summary>Original filename</summary>\n\n'+chr(96)+r['old']+chr(96)+'\n\n</details>'])
    write('guide/records.md','\n\n'.join(lines))


def ref(p):
    return 'Ref. ' + str(p['ref']) if p['ref'] else 'Further reading'


def related(p):
    return [(label, r) for key, label in [('data', 'Data'), ('code','Code')]
            for r in LIB[key] if p['id'] == r['paper']]


def citation(p):
    return (', '.join(p['authors']) + ' (' + str(p['year']) + '). ' +
            p['title'].rstrip('. ') + '. ' + p['source'].rstrip('. ') + '. ' + p['url'])


def nav(pre, active=''):
    entries = [('Home','README.md'), ('News','guide/updates.md'), ('Papers','papers/README.md'),
               ('Datasets','datasets/README.md'), ('Code','code/README.md'),
               ('Review guide','guide/README.md')]
    return '  /  '.join('**' + s + '**' if active == s else link(s, pre+u) for s, u in entries)


def layer_links(gid, pre, active=''):
    items = []
    for kind, label, _ in TYPES:
        text = label + ' (' + str(len(listed(kind,gid))) + ')'
        items.append('**'+text+'**' if kind == active else link(text, target(gid, kind, pre)))
    return ' ·  '.join(items)


def layer_table(pre=''):
    rows = ['| Observation target | Review | Papers | Datasets | Code |',
            '|:--|:--|:--:|:--:|:--:|']
    for gid, g in G.items():
        title = g['title']
        cells = ['**'+link(title, target(gid, prefix=pre))+'**', section(g)]
        cells += [link(str(len(listed(k,gid))), target(gid,k,pre)) for k,_,_ in TYPES]
        rows.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(rows)


def paper(p):
    gid = p['group']
    g = G[gid]
    if p.get('summary'):
        notes='## Findings\n\n'+'\n\n'.join(p['summary'])+'\n\n## Interpretation\n\n'+'\n\n'.join(p['scope'])
    else:
        body = read(p['file'])
        start = body.index('## Abstract')
        notes = body[start:].split(END,1)[0].strip()
        notes = notes.replace('github.com/vivianma97/ ABC-Stacking-for-Subglacial-Lakes',
                              'github.com/vivian-ma97/ABC-Stacking-for-Subglacial-Lakes')
        assert '## Conclusion' in notes
        p['notes'] = [v.strip() for v in notes[len('## Abstract'):].split('## Conclusion',1)]
    urls = [link('Publisher' if 'arxiv.org' not in p['url'] else 'Preprint', p['url'])]
    urls += [link(label + ' · ' + r['title'], r['url']) for label, r in related(p)]
    urls += ['[Citation](#citation)']
    if p.get('old'):
        urls.append(link('Original index entry',archive(p, '../../')))
    lines = [nav('../../'), link(g['title'], 'README.md') + ' / ' + p['topic'],
             '# ' + p['title'], '**' + ', '.join(p['authors']) + '**',
             f"*{p['source']}* · {p['year']} · {ref(p)} · {p['doi']}", '  ·  '.join(urls)]
    if p['also']:
        lines.append('Also relevant to ' + ', '.join(link(G[h]['title'],target(h,prefix='../../'))
                                                       for h in p['also']) + '.')
    notice = ('> '+p['status']+' / '+p['region']+' / Bilingual reading note, '+p['added']) if p.get('summary') else '> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.'
    lines += [notice, notes, END, '## Citation', FENCES+'text\n'+citation(p)+'\n'+FENCES,
              '---', layer_links(gid, '../../')]
    write(p['file'],'\n\n'.join(lines))


def resource_links(p):
    parts=[link('Preprint' if 'arxiv.org' in p['url'] else 'Paper', p['url'])]
    for kind, label in (('data','Data'),('code','Code')):
        entries=[r for r in LIB[kind] if r['paper']==p['id']]
        for j,r in enumerate(entries,1):
            caption=label
            if len(entries)>1:
                caption = label+' ('+r.get('short',r['title'])+')'
            parts.append(link(caption,r['url']))
    return ' · '.join(parts)


def paper_table(items, pre):
    rows = ['| Year | Article & reading notes | Task | Links |','|:--|:--|:--|:--|']
    for p in items:
        detail = p['author'] + (' et al.' if len(p['authors']) > 1 else '') + ' · ' + ref(p)
        if p.get('status'):
            detail += ' · ' + p['status']
        rows.append(f"| {p['year']} | **{link(p['title'], pre+p['file'])}**<br>{detail} | {p['topic']} | " +
                    resource_links(p)+' |')
    return '\n'.join(rows)


def resources(items, pre):
    rows = ['| Resource | Coverage and use | Linked paper |','|:--|:--|:--|']
    for r in items:
        p = P.get(r['paper'])
        companion = '—'
        if p:
            companion = link(p['author'] + ' (' + str(p['year']) + ')', pre+p['file'])
            companion += ''.join('<br>'+link(s['title'], s['url']) for label,s in related(p) if s != r)
        rows.append('| **'+link(r['title']+' ↗',r['url'])+'**<br>'+r['org']+' | '+r['en']+' | '+companion+' |')
    return '\n'.join(rows)


def index(kind, label, folder):
    intro = {
        'papers': 'Open a title for authors, notes and a citation. Reference numbers follow the review manuscript. Each work is counted once under its primary target. Some studies cover Greenland, other regions or general radar methods.',
        'data': 'Open an archive or data record via the resource name. The collection includes observations, annotations, inventories and derived maps. Check the location, survey, version, licence and processing level before use.',
        'code': 'Open a repository via the project name. Projects include implementations, processing tools and research previews. Availability and reuse terms vary. A link indicates neither replication nor endorsement.'
    }[kind]
    main = [nav('../',label), '# '+label, intro]
    if kind == 'papers':
        main += [layer_table('../'), 'Jump to a section below or open a chapter for its cross-references.',
                 ' ·  '.join(link(g['title'],'#'+g['folder']) for g in G.values())]
    else:
        main += ['A linked paper identifies a documented relationship. A dash indicates a stand-alone resource.']
    for gid,g in G.items():
        items = listed(kind,gid)
        table = resources if kind != 'papers' else paper_table
        main += ['<a name="'+g['folder']+'"></a>\n\n## '+g['title']+' · '+str(len(items)),
                 section(g)+'  /  '+layer_links(gid, '../'),table(items,'../')]
        lines = [nav('../../'), '# '+g['title'], '**'+section(g)+'** · '+g['zh'],
                 g['en'], layer_links(gid, '../../', kind), intro, table(items,'../../')]
        if kind == 'papers':
            extra = [p for p in P.values() if gid in p['also']]
            if extra:
                lines += ['## Related work in other chapters', paper_table(extra, '../../')]
        else:
            lines += ['A dash indicates a stand-alone resource.']
        lines += ['---', link('All '+label.lower(),'../README.md')+' · '+link('All layers','../../README.md')]
        write(target(gid,kind),'\n\n'.join(lines))
    if kind == 'papers':
        main += ['---','[Alternate source records](alternate-records/README.md) · [Download the citation index](../catalog/papers.csv)']
    write(folder+'/README.md','\n\n'.join(main))


def homepage():
    additions=[p for p in P.values() if p.get('added')==LIB['checked']]
    new=[p for p in additions if not p['ref']]
    lines=[nav('../'), '# Literature update · 22 December 2026',
           f'{len(additions)} additions to the collection. {len(new)} supplement the review bibliography. The entry for Yan et al. corresponds to reference 111. The notes below are editorial summaries.',
           '本次补入 15 篇，其中 14 篇作为拓展阅读，另 1 篇为原稿 [111]。两篇 arXiv 预印本单列出版状态。Ma 等按已分配的卷期标为 2027 年。文献笔记由编者概述。']
    lines.append('[Zotero / EndNote · RIS](../catalog/december-2026.ris)')
    for gid,g in G.items():
        lines += ['## '+g['title']+' / '+g['zh']]
        for p in listed('papers',gid):
            if p not in additions:
                continue
            extra=[link('Reading note','../'+p['file']),resource_links(p)]
            lines += ['### '+p['title'],f"**{', '.join(p['authors'])}** · {p['year']}\n\n*{p['source']}* · {p['status']} · {p['region']}",
                      p['summary'][0]+' '+p['scope'][0],p['summary'][1]+p['scope'][1],'  /  '.join(extra)]
    lines+=['---','The update covers selected papers on Antarctic radar interpretation, with related experiments and benchmarks labelled separately. DOI and publication status were checked against journal records, author repositories or arXiv. The list is selective.']
    write('guide/updates.md','\n\n'.join(lines))
    # One row links the publication and its documented companion resources.
    menu = ' · '.join(link(label, href) for label,href in [
        ('News','#news'),('Overview','#overview'),('Papers','papers/README.md'),
        ('Datasets','datasets/README.md'),('Code','code/README.md'),
        ('Radar profile','#profile'),('Citation','#citation'),('中文','guide/zh.md')])
    featured = {
      'a': [(70,'SnACC DML','Accumulation from five dated horizons'),
            (27,'Snow layer tracking','Greenland snow radar'),
            (71,'Wavelet residual network','Crevasses in McMurdo and Greenland')],
      'b': [(73,'EDML chronology','Dating nine internal reflectors'),
            (38,'IRHMapNet','Tracing internal reflecting horizons'),
            (47,'MorphoLayerTrace','Semi-automatic layer annotation'),
            (75,'Repeat surveys','Change detection on 2014 and 2016 profiles')],
      'c': [(43,'IceAnatomy','Surface and bed segmentation'),
            (76,'Dome C','Bed elevation and thickness ensembles'),
            (59,'STGM','Bed topography from sparse observations'),
            (83,'ICIBS (preprint)','Along-track context for ice boundaries')],
      'd': [(20,'ABC-Stacking','Lake detection in the Gamburtsev Mountains'),
            (61,'SSIGAN','Basal wetness in East Antarctica'),
            (78,'Radar film','Secondary reflections from lake floors'),
            (80,'COLDEX','Basal ice units south of Dome A')],
      'm': [(81,'CyCoRS','Self-supervised features for two tasks'),
            (82,'Few-shot learning','Pixel classification across MCoRDS surveys')]
    }
    blocks=[]
    for gid,g in G.items():
        heading = ('II & IV' if gid=='m' else g['sec'])+'  '+g['title']
        block=['### '+heading,'',layer_links(gid,''),'',
               '| Study | Observation or task | Links |','|:--|:--|:--|']
        for i,name,description in featured[gid]:
            p=P[i]
            block.append('| **'+link(name,p['file'])+'** | '+description+' | '+resource_links(p)+' |')
        if gid=='c':
            pr=next(r for r in LIB['code'] if r['title']=='PickFormer')
            block.append('| **PickFormer** | Frequency–spatial ice–bed picking | '+link('Code',pr['url'])+' |')
        blocks.append('\n'.join(block))
    write('README.md',f"""# {TITLE}

Qian Ma · Li He · Wenhao Luo · Chen Lv · Tiantian Feng · Tong Hao

**{menu}**

[![Figure 1 from the review. Scientific motivation, airborne observations, interpretation challenges and the proposed Antarctic RES framework.](assets/foundation-model-roadmap.png)](assets/foundation-model-roadmap.png)

*Fig. 1. Scientific motivation and conceptual pathway for foundation-model-enabled Antarctic RES interpretation.* [Full resolution](assets/foundation-model-roadmap.png)

## News

- **2026-12-22**  Added [15 literature records](guide/updates.md), including two preprints and the study cited as Ref. 111. [Zotero / EndNote](catalog/december-2026.ris)
- **2026-12-22**  Added the [AGAP–GAMBIT profile](guide/gambit.md) and direct links to 10 datasets and 2 code repositories.
- **2026-08-05**  [Original collection](guide/records.md) with 70 reading records. Three [duplicate records](papers/alternate-records/README.md) are preserved separately.

## Overview

This repository accompanies our [review of Antarctic radio-echo sounding](guide/README.md). Section III follows the ice sheet from the snow surface to the subglacial environment. Sections IV–VI propose a research roadmap for Antarctic RES foundation models.

**[{len(P)} papers](papers/README.md) · [{len(LIB['data'])} datasets](datasets/README.md) · [{len(LIB['code'])} code projects](code/README.md) · [Citation index](catalog/papers.csv)**

{layer_table()}

## Selected studies

Each study name opens a reading note. **Paper**, **Data** and **Code** link directly to the publication and its documented resources. A missing link means we have not confirmed a corresponding release.

{chr(10).join(chr(10)+block+chr(10) for block in blocks)}

## Profile

**AGAP–GAMBIT  /  East Antarctica  /  9 January 2009  /  MCRDS 20090109_04_019**

[![Airborne radar echoes, with file-supplied surface and bed picks plotted against two-way travel time.](assets/gambit-019-picks.png)](guide/gambit.md)

The surface return (blue) stays near 2 µs. The bed return (red) arrives about 20 µs later at 6 km than at 29 km. These picks come from the radar file. [Survey](https://pgg.ldeo.columbia.edu/data/agap-gambit) · [Profile notes](guide/gambit.md) · [Plotting code](tools/plot_profile.py)

## Getting started

Use the links above to browse on GitHub. For offline search, download the repository and open [index.html](index.html) in a browser. You can select a chapter, search by author or reference number, switch between English and Chinese, and move along the measured profile.

[Update the collection](tools/README.md) · [Metadata](catalog/library.json) · [Back to overview](#overview)

## Citation

For individual papers, data and software, cite the original sources linked above. The companion review is currently listed by its manuscript title.

> Qian Ma, Li He, Wenhao Luo, Chen Lv, Tiantian Feng and Tong Hao. *{TITLE}*. Manuscript.
""")
    write('guide/gambit.md',"""[Home](../README.md)  /  [Ice–bed interface](../papers/03-ice-bed/README.md)  /  [Basal interpretation](../papers/04-basal-environments/README.md)

# AGAP–GAMBIT  /  20090109_04_019

On 9 January 2009 a Twin Otter survey crossed East Antarctica over the Gamburtsev region. This frame runs from 80.8582° S, 74.3494° E to 81.2898° S, 74.0703° E. The 1,617 radar traces span approximately 48.45 km.

![Original measurements plotted with the surface and bed return times recorded in the MAT file](../assets/gambit-019-picks.png)

The blue line shows the surface return. The red line follows the bed where a pick is available. Compare the deep trough near 6 km with the crest near 29 km. The two-way travel time changes by about 20 µs while the surface remains close to 2 µs. Converting a time interval to thickness requires a wave speed and a firn correction. Identifying water requires further evidence such as calibrated reflectivity and the local hydraulic setting.

2009 年 1 月 9 日的这段测线位于东南极甘布尔采夫山脉地区，全长约 48.45 km，共 1,617 道。蓝线和红线分别来自文件记录的冰面与冰底拾取。约 6 km 和 29 km 处，冰底回波走时相差约 20 µs，而冰面回波都在 2 µs 附近。将走时差换算为冰厚需要波速与粒雪修正。仅凭图上亮暗不能判定有无冰下水体。

## Data and plotting

- Source frame **Data_img_02_20090109_04_019.mat**, MCRDS, season **2009_Antarctica_TO_Gambit**, from the example distributed with PickFormer Studio. See the [AGAP–GAMBIT project](https://pgg.ldeo.columbia.edu/data/agap-gambit) and [Open Polar Radar archive](https://data.cresis.ku.edu/).
- The display uses 10 log₁₀ of the stored power over 0–45 µs, with constant display limits of −146 and −84 dB. Darker returns have greater displayed power. Absolute backscatter has not been calibrated for this plot.
- Along-track distance is the cumulative sum of short horizontal steps on the WGS84 ellipsoid. Of 1,617 traces, 1,615 have finite bed times. Two missing picks at the start remain blank. The overlay displays file picks, independent of any model predictions.
- [Plotting script](../tools/plot_profile.py) · [Profile coordinates and file picks](../catalog/gambit-019.json) · [Unmarked display](../assets/gambit-019.png)
""")


def guide():
    write('guide/README.md', f"""{nav('../','Review guide')}

# From radar observations to a research roadmap

*{TITLE}*

Qian Ma, Li He, Wenhao Luo, Chen Lv, Tiantian Feng and Tong Hao

The review draws on two bodies of published work. Section II surveys Earth observation (EO) foundation models. Section III examines how researchers interpret radar soundings. Sections IV–VI propose how to connect them, evaluate transfer and develop Antarctic RES models.

![Framework from the companion review](../assets/foundation-model-roadmap.png)

## II · Learning from Earth observation

The review examines pretraining data, representation learning, architectures and adaptation. In a radargram, horizontal distance follows a flight line and the vertical axis often records two-way travel time. An augmentation can change the apparent order of layers or the depth of the bed. This geometry matters when adapting methods developed for optical or synthetic aperture radar imagery.

## III · Interpreting the ice sheet

{layer_table('../')}

"""+'\n\n'.join('**'+g['sec']+' · '+g['title']+'**\n\n'+g['en'] for g in list(G.values())[:4])+"""

## IV · Proposed framework

[Shared methods](../papers/05-shared-methods/README.md) illustrate building blocks such as denoising, representation learning and sparse supervision. The roadmap asks whether representations learned from radar profiles can transfer across tasks, instruments and regions. Each transfer claim requires its own evaluation.

## V · Proposed evaluation

Keep flight lines together when defining train and test splits. Hold out a region, a sensor or a campaign to test transfer. Record processing history and examine spatial overlap with derived training products. Pair task-specific accuracy with checks on layer ordering, reflector continuity, uncertainty and inference cost.

## VI · Research priorities in Table VIII

| Horizon | Questions for future work |
|:--|:--|
| Near term | Can survey identifiers, provenance and label quality be standardized? Which errors persist on held-out campaigns? |
| Medium term | Can multi-system training, instrument-specific adaptation and physical constraints improve generalization? |
| Long term | Can survey-scale models deliver traceable predictions with uncertainty across instruments and regions? |

This site indexes research resources. Project-level datasets and baseline code belong to their respective providers. The evaluation above is a proposal in the review.

[Original collection](records.md)  ·  [中文导航](zh.md)
""")
    rows = []
    for gid,g in G.items():
        links = [link(str(len(listed(k,gid))), target(gid,k,'../')) for k,_,_ in TYPES]
        rows.append('| **'+g['zh']+'**<br>'+section(g)+' | '+g['cn']+' | '+' | '.join(links)+' |')
    write('guide/zh.md',"""[首页](../README.md)  /  [论文](../papers/README.md)  /  [数据集](../datasets/README.md)  /  [代码](../code/README.md)

# 南极冰盖冰雷达资源库

![综述图 1](../assets/foundation-model-roadmap.png)

[图 1 原图](../assets/foundation-model-roadmap.png) · [新增文献与中文笔记](updates.md) · [甘布尔采夫实测剖面](gambit.md)

沿综述第 III 节，从冰盖表面依次进入粒雪、冰内层、冰底界面和冰下环境。点击数字可直接浏览相应类别。跨层位的方法与综述单独列出。

| 观测对象 | 研究问题 | 论文 | 数据集 | 代码 |
|:--|:--|:--:|:--:|:--:|
"""+'\n'.join(rows)+"""

## 三条阅读路径

- **追踪冰内反射层**　从 """+link('IRHMapNet','../'+P[38]['file'])+""" 进入雷达剖面、标注掩膜与代码。
- **定位冰底界面**　从 """+link('IceAnatomy','../'+P[43]['file'])+""" 了解表面和冰底标注、数据划分与基线实验。
- **识别冰下湖**　从 """+link('ABC-Stacking','../'+P[20]['file'])+""" 查看东南极甘布尔采夫山脉的应用，再对照[冰下湖目录与雷达测线](../datasets/04-basal-environments/README.md)了解数据来源。

## 综述与研究路线

第 II 节回顾对地观测基础模型，第 III 节梳理冰雷达解译研究，第 IV 至 VI 节提出面向南极冰雷达基础模型的框架、评测思路与分阶段路线。库中也收录了格陵兰等区域的迁移研究。实际使用时，请核对调查区域、数据版本、项目开放程度和使用条款。

论文页中的 Ref. 编号对应综述参考文献。Further reading 表示补充阅读。文章标题、引文及原始摘录保留英文。新增条目另附中文研究笔记。下载后用浏览器打开 [index.html](../index.html)，即可切换中文界面并检索资源。
""")
    lines = ['[Papers](../README.md) / [Home](../../README.md)', '# Alternate records',
             'The following original files duplicate a work already in the index. Each pair shares a DOI. The original filenames are listed in the index. A stray email address has been removed from the text of record 08. Use the indexed record for current links.',
             '| Indexed record | Alternate file | Original index |\n|:--|:--|:--|']
    for r in LIB['alternates']:
        p = P[r['to']]
        lines[-1] += '\n| '+link(p['title'],'../../'+p['file'])+' | '+link('Preserved file',Path(r['file']).name)+' | '+link('Index entry',archive(r, '../../'))+' |'
    write('papers/alternate-records/README.md','\n\n'.join(lines))


def reading_list():
    """Export the dated additions with author order and publication status preserved."""
    rows=[]
    for p in LIB['papers']:
        if p.get('added')!=LIB['checked']:
            continue
        typ={'Conference paper':'CONF','Preprint':'UNPB'}.get(p['status'],'JOUR')
        rows.append('TY  - '+typ)
        rows.append('TI  - '+p['title'])
        for name in p['authors']:
            family=next((part for part in ['Dal Corso'] if name.endswith(' '+part)),name.split()[-1])
            rows.append('AU  - '+family+', '+name[:-len(family)].strip())
        rows.append('PY  - '+str(p['year']))
        venue=re.split(r' \d+(?:\(|,|$)',p['source'],maxsplit=1)[0]
        rows.append(('JO  - ' if typ=='JOUR' else 'T2  - ')+venue)
        parts=re.search(r' (\d+)(?:\((\d+)\))?(?:, ([\w]+)(?:–(\d+))?)?$',p['source'])
        if parts:
            for k,v in zip(('VL','IS','SP','EP'),parts.groups()):
                if v:
                    rows.append(k+'  - '+v)
        rows.extend(['DO  - '+p['doi'],'UR  - '+p['url'],'KW  - '+p['topic'],
                     'N1  - '+p['status']+' · '+p['region']+' · '+ref(p),'ER  -',''])
    write('catalog/december-2026.ris','\n'.join(rows))

def build():
    assert len(P) == len(LIB['papers']) == len({p['doi'].lower() for p in P.values()})
    assert len(P) == len({p['file'] for p in P.values()})
    for kind in ('data','code'):
        assert len(LIB[kind]) == len({x['url'] for x in LIB[kind]})
        for r in LIB[kind]:
            assert r['group'] in G and (r['paper'] is None or r['paper'] in P)
    for p in P.values():
        assert p['group'] in G and set(p['also']) <= set(G)
        paper(p)
    for k, label, folder in TYPES:
        index(k,label,folder)
    homepage()
    source_index()
    guide()
    reading_list()
    with (ROOT/'catalog/papers.csv').open('w', newline='', encoding='utf-8-sig') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['Section','Primary topic','Year','Title','Authors','Venue','Review reference','DOI','Link','Notes','Data','Code','Original index entry','Publication status','Region','Added','Reading note','中文笔记'])
        for gid,g in G.items():
            for p in listed('papers',gid):
                out.writerow([g['sec'], p['topic'],p['year'],p['title'],'; '.join(p['authors']),p['source'],
                              p['ref'] or '',p['doi'],p['url'],p['file'],
                              *[' | '.join(r['url'] for t,r in related(p) if t==k) for k in ('Data','Code')],
                              archive(p, BLOB),p.get('status',''),p.get('region',''),p.get('added',''),*p.get('summary',['',''])])
    payload = json.dumps(LIB,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    def embed(name):
        return 'data:image/png;base64,' + base64.b64encode((ROOT/'assets'/name).read_bytes()).decode('ascii')
    site = (read('tools/site.html').replace('__FIG1__',embed('foundation-model-roadmap.png'))
            .replace('__RADAR__',embed('gambit-019.png')).replace('__FLIGHT__',read('catalog/gambit-019.json').strip())
            .replace('__REVIEW__',TITLE).replace('__LIB__',payload))
    write('index.html', site)
    print('Built', ' / '.join(f'{len(LIB[k])} {label}' for k,label,_ in TYPES))


if __name__ == '__main__':
    build()

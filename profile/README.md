<div align="center">

<img src="https://raw.githubusercontent.com/IOExtend/.github/main/profile/banner.png" alt="IOExtend Banner" width="100%" style="max-width: 960px; border-radius: 12px;" />

# IOExtend

**Pure managed .NET libraries and cross-platform CLI tools for BIM and CAD interoperability.**

*Read, inspect, and convert building models and drawings without the authoring software, its API, or additional native libraries installed.*

---

[![GitHub Organization](https://img.shields.io/badge/GitHub-IOExtend-181717?style=flat-square&logo=github)](https://github.com/IOExtend)
[![NuGet downloads for all IOExtend packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IOExtend&label=NuGet%20downloads&style=flat-square&color=004880&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/.NET-8.0%20%7C%2010.0-512BD4?style=flat-square&logo=dotnet)](https://dotnet.microsoft.com/)
[![Clean-Room](https://img.shields.io/badge/Specification-Clean--Room-10B981?style=flat-square)](https://github.com/IOExtend)

</div>

<br/>

## The Ecosystem

IOExtend is a set of independent .NET engines, each reading one family of BIM or CAD formats, plus a neutral scene model and a standalone HTML viewer. The engines use managed code without additional native libraries, for use in CI/CD pipelines, web backends, and desktop engineering software.

### Engines

<table>
<thead><tr><th>Project</th><th>Downloads</th></tr></thead>
<tbody>
<tr>
<td>

**[RvtIO](https://github.com/IOExtend/RvtIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-F2A33A?style=flat-square&logo=github)](https://ioextend.github.io/RvtIO/) [![NuGet](https://img.shields.io/nuget/v/RvtIO?style=flat-square&color=F2A33A&logo=nuget)](https://www.nuget.org/packages/RvtIO) [![Release](https://img.shields.io/github/v/release/IOExtend/RvtIO?style=flat-square&color=F2A33A)](https://github.com/IOExtend/RvtIO/releases) &nbsp; `Amber` `#F2A33A`

</td>
<td align="center">

[![NuGet downloads for all RvtIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.RvtIO&label=&style=flat-square&color=F2A33A&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#rvtio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.rvt`, `.rfa` (Revit 2020–2026 tested, 2027 partial)

**Key Capabilities** &nbsp; Elements, parameters, geometry, file metadata and project information, `FilteredElementCollector` queries, triangle meshes with one shared mesh per family symbol (`ElementMeshes`), IFC2X3 and JSON export; `RvtIO.Scene` turns a project into an IOScene scene. The main branch also has PDF printing and limited RVT/RFA save-as and record rewriting for local non-workshared files

</td></tr>
<tr>
<td>

**[NwcIO](https://github.com/IOExtend/NwcIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-3B82F6?style=flat-square&logo=github)](https://ioextend.github.io/NwcIO/) [![NuGet](https://img.shields.io/nuget/v/NwcIO?style=flat-square&color=3B82F6&logo=nuget)](https://www.nuget.org/packages/NwcIO) [![Release](https://img.shields.io/github/v/release/IOExtend/NwcIO?style=flat-square&color=3B82F6)](https://github.com/IOExtend/NwcIO/releases) &nbsp; `Azure Blue` `#3B82F6`

</td>
<td align="center">

[![NuGet downloads for all NwcIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.NwcIO&label=&style=flat-square&color=3B82F6&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#nwcio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.nwc`, `.nwd`, `.nwf` (Navisworks 2016–2026 tested)

**Key Capabilities** &nbsp; Scene hierarchy, meshes, materials decoded from the file, element GUIDs and IFC GlobalIds, property tabs and properties; viewpoints and redlines; JSON export; writes `.nwc` in a layout tested with NwcIO. Opening these files in Autodesk Navisworks remains unverified; `NwcIO.Scene` turns a model file into an IOScene scene in metres with element GUIDs, IFC GlobalIds, property tabs and file materials. The main branch also decodes scene trees with partition nodes (`.nwd`) and linked Revit placements. *Frozen, bug fixes only:* IFC2X3/IFC4, glTF, OBJ and HTML export, clash detection, grouping and matrix, HTML clash report, BCF 2.1, measure, grids, revision diff, TimeLiner, selection and search sets, appearance profiler, mesh clipper, Navisworks XML

</td></tr>
<tr>
<td>

**[IfcIO](https://github.com/IOExtend/IfcIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-A855F7?style=flat-square&logo=github)](https://ioextend.github.io/IfcIO/) [![NuGet](https://img.shields.io/nuget/v/IfcIO?style=flat-square&color=A855F7&logo=nuget)](https://www.nuget.org/packages/IfcIO) [![Release](https://img.shields.io/github/v/release/IOExtend/IfcIO?style=flat-square&color=A855F7)](https://github.com/IOExtend/IfcIO/releases) &nbsp; `Electric Violet` `#A855F7`

</td>
<td align="center">

[![NuGet downloads for all IfcIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IfcIO&label=&style=flat-square&color=A855F7&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#ifcio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.ifc`, `.ifczip`

**Key Capabilities** &nbsp; Reads and writes ISO 10303-21 STEP for buildingSMART IFC2x3 CV 2.0 and IFC4, spatial hierarchy, properties and meshes, `IfcApi` facade, 5D cost schedules, IDS 1.0 audit, JSON export; `IfcIO.Scene` converts a model into an IOScene scene. *Frozen, bug fixes only:* HTML viewer, glTF/OBJ export, clash, measure, grids, diff, BCF 2.1, 4D work-schedule logic

</td></tr>
<tr>
<td>

**[DwgIO](https://github.com/IOExtend/DwgIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-38BDF8?style=flat-square&logo=github)](https://ioextend.github.io/DwgIO/) [![NuGet](https://img.shields.io/nuget/v/DwgIO?style=flat-square&color=38BDF8&logo=nuget)](https://www.nuget.org/packages/DwgIO) [![Release](https://img.shields.io/github/v/release/IOExtend/DwgIO?style=flat-square&color=38BDF8)](https://github.com/IOExtend/DwgIO/releases) &nbsp; `Sky Blue` `#38BDF8`

</td>
<td align="center">

[![NuGet downloads for all DwgIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.DwgIO&label=&style=flat-square&color=38BDF8&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#dwgio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.dwg` (AutoCAD R2004, R2010, R2013, R2018)

**Key Capabilities** &nbsp; Version detection (R13–R2018), section container and decompression, drawing metadata, thumbnail and handle map, LINE/CIRCLE/ARC/POINT geometry and JSON export; [DwgIO.Scene](https://www.nuget.org/packages/DwgIO.Scene) provides IOScene conversion and export APIs. The CLI writes scene JSON, OBJ, GLB, SVG and offline HTML with a 2D drawing mode. R13–R2000 and R2007 are planned

</td></tr>
<tr>
<td>

**[PlaIO](https://github.com/IOExtend/PlaIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-EC4899?style=flat-square&logo=github)](https://ioextend.github.io/PlaIO/) [![NuGet](https://img.shields.io/nuget/v/PlaIO?style=flat-square&color=EC4899&logo=nuget)](https://www.nuget.org/packages/PlaIO) [![Release](https://img.shields.io/github/v/release/IOExtend/PlaIO?style=flat-square&color=EC4899)](https://github.com/IOExtend/PlaIO/releases) &nbsp; `Pink` `#EC4899`

</td>
<td align="center">

[![NuGet downloads for all PlaIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.PlaIO&label=&style=flat-square&color=EC4899&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#plaio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.pla`, `.pln` (Archicad 27, 29, 30), `.bimx` cover

**Key Capabilities** &nbsp; File kind detection, container header, `BL`/`DY` block index, raw and zero-mask payload decoding, object directory search, BIMx PNG cover, text reports and directory JSON. Preview: the released package does not read elements, parameters or geometry. The main branch also decodes elements, storeys, grids and supported properties, with geometry for supported slabs and straight walls, and its `PlaIO.Scene` adapter maps them into IOScene; neither is on NuGet yet

</td></tr>
<tr>
<td>

**[TdbIO](https://github.com/IOExtend/TdbIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-22C55E?style=flat-square&logo=github)](https://ioextend.github.io/TdbIO/) [![NuGet](https://img.shields.io/nuget/v/TdbIO?style=flat-square&color=22C55E&logo=nuget)](https://www.nuget.org/packages/TdbIO) [![Release](https://img.shields.io/github/v/release/IOExtend/TdbIO?style=flat-square&color=22C55E)](https://github.com/IOExtend/TdbIO/releases) &nbsp; `Green` `#22C55E`

</td>
<td align="center">

[![NuGet downloads for all TdbIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.TdbIO&label=&style=flat-square&color=22C55E&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#tdbio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.db1`, `.db2`, DBV@, `.dg`, `.dg.dpm`, `.lay`, `.trb`, `.nc1`, `.tpl`, `.rpt`, `.xsr` (Tekla Structures)

**Key Capabilities** &nbsp; Reads model databases, typed objects and their relationships, drawing data, layouts, snapshots, DSTV NC files, templates and reports. Exports native JSON and legacy IFC2x3/IFC4. [`TdbIO.Scene`](https://www.nuget.org/packages/TdbIO.Scene) converts supported geometry, classes, saved views and reference models to IOScene. The CLI also exports standalone HTML. Approximate or missing part geometry is reported as conversion warnings. Preview, read-only

</td></tr>
<tr>
<td>

**[PclIO](https://github.com/IOExtend/PclIO)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-2DD4BF?style=flat-square&logo=github)](https://ioextend.github.io/PclIO/) [![NuGet](https://img.shields.io/nuget/v/PclIO?style=flat-square&color=2DD4BF&logo=nuget)](https://www.nuget.org/packages/PclIO) [![Release](https://img.shields.io/github/v/release/IOExtend/PclIO?style=flat-square&color=2DD4BF)](https://github.com/IOExtend/PclIO/releases) &nbsp; `Teal` `#2DD4BF`

</td>
<td align="center">

[![NuGet downloads for all PclIO packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.PclIO&label=&style=flat-square&color=2DD4BF&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#pclio)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; Point clouds: `.e57`, `.rcp`/`.rcs`, `.lgsx`/`.lgs`, `.ptg`, `.fls`, `.srf`, `.c3db`, `.las`/`.laz`/`.copc.laz`, `.pcd`, `.ply`, `.pts`, `.ptx`, `.xyz`, `.sbf`, `.pnts`, Potree, EPT, `.bin` (CCB2)

**Key Capabilities** &nbsp; Content-based format detection, scans with bounds, transforms and metadata, streaming point reads with a limit and a subsampling step, LAS 1.2/1.4, XYZ, PTS and JSON export, `pclio` CLI. `PclIO.Scene` turns a cloud into an IOScene scene in metres: one element per scan, point geometry with normals, scan properties as text; it ships with the engine

</td></tr>
</tbody>
</table>

### Scene model and viewer

<table>
<thead><tr><th>Project</th><th>Downloads</th></tr></thead>
<tbody>
<tr>
<td>

**[IOScene](https://github.com/IOExtend/IOScene)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Contract-10B981?style=flat-square&logo=github)](https://github.com/IOExtend/IOScene/blob/main/docs/contract.md) [![NuGet](https://img.shields.io/nuget/v/IOScene?style=flat-square&color=10B981&logo=nuget)](https://www.nuget.org/packages/IOScene) [![Release](https://img.shields.io/github/v/release/IOExtend/IOScene?style=flat-square&color=10B981)](https://github.com/IOExtend/IOScene/releases) &nbsp; `Emerald` `#10B981`

</td>
<td align="center">

[![NuGet downloads for all IOScene packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IOScene&label=&style=flat-square&color=10B981&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#ioscene)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; Scene `.json` (`"Kind": "ioscene"`)

**Key Capabilities** &nbsp; Neutral scene model for tessellated BIM and CAD data: elements, instanced geometry, materials, typed properties, models, levels, grids, viewpoints, 4D schedules, clash results. Metres, right-handed, Z up. `SceneJson` reader/writer and `Validate()`. No dependencies. Stable from 0.1.0: a patch adds or fixes, a breaking change waits for 0.2.0

</td></tr>
<tr>
<td>

**[IOViewer](https://github.com/IOExtend/IOViewer)** &nbsp; [![Docs](https://img.shields.io/badge/Docs-Online-06B6D4?style=flat-square&logo=github)](https://ioextend.github.io/IOViewer/) [![NuGet](https://img.shields.io/nuget/v/IOViewer?style=flat-square&color=06B6D4&logo=nuget)](https://www.nuget.org/packages/IOViewer) [![Release](https://img.shields.io/github/v/release/IOExtend/IOViewer?style=flat-square&color=06B6D4)](https://github.com/IOExtend/IOViewer/releases) &nbsp; `Cyan` `#06B6D4`

</td>
<td align="center">

[![NuGet downloads for all IOViewer packages](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IOViewer&label=&style=flat-square&color=06B6D4&logo=nuget)](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#ioviewer)

</td>
</tr>
<tr><td colspan="2">

**Primary Formats** &nbsp; `.glb`, `.obj`, JSON; `.ifc`, `.ifczip`, `.rvt`, `.nwc` and supported point clouds with the tool → `.html`

**Key Capabilities** &nbsp; One self-contained HTML file that works offline (three.js embedded): model tree and properties, view cube, up to six section planes or a section box, distance measurement, viewpoints and tour, clash results, 4D schedule player, Russian and English interface. Built on IOScene from 0.3.0; the `ioviewer` tool reads IFC, Revit, Navisworks caches and supported point clouds through `IfcIO.Scene`, `RvtIO.Scene`, `NwcIO.Scene` and `PclIO.Scene`. The library takes the `SceneDocument` directly. The main branch also reads Revit families (`.rfa`) and `.nwd` files and has eleven interface languages; these are not in a release yet

</td></tr>
</tbody>
</table>

---

## Architecture

- **Engines are leaves.** RvtIO, NwcIO, IfcIO, DwgIO, PlaIO, TdbIO, and PclIO each read their own format, and some also write it. No engine references another IOExtend package or a scene type.
- **Keep native decoding in the engine.** The engine owns container I/O, format models and the geometry decoded from the file. New target-format exports, generic presentation and coordination use optional packages or tools.
- **IOScene is the neutral contract.** A scene holds what a viewer or coordination tool shows, filters, measures, or tests. It is not an authoring model, and no source file is rebuilt from it.
- **Adapters live with their engine.** `<Engine>.Scene` turns an engine's model into an IOScene `SceneDocument`. It ships on the engine's version and tag, depends on exactly that engine version, and uses only the engine's public API.
- **Consumers depend on IOScene only.** From 0.3.0 the IOViewer library references IOScene and no engine. Only command line tools combine several adapters.
- **Frozen extras.** Viewer, export, and coordination features inside IfcIO and NwcIO get bug fixes only. They stay available and are removed no earlier than that engine's 1.0, and only after a published replacement exists.
- **Preserve existing consumers during extraction.** Keep public library and CLI entry points compatible. Compare the old and new outputs on the same inputs, check package compatibility, and verify adapter consumers before switching them to a replacement.

```mermaid
flowchart LR
  ifc[".ifc / .ifczip"] --> IfcIO
  rvt[".rvt / .rfa"] --> RvtIO
  nwc[".nwc / .nwd / .nwf"] --> NwcIO
  dwg[".dwg"] --> DwgIO
  pla[".pla / .pln / .bimx"] --> PlaIO
  tdb[".db1 / .db2 / .nc1 / .tpl"] --> TdbIO
  pcl[".e57 / .rcs / .las / .ptg / ..."] --> PclIO

  IfcIO --> IfcIOScene["IfcIO.Scene"]
  RvtIO --> RvtIOScene["RvtIO.Scene"]
  TdbIO --> TdbIOScene["TdbIO.Scene"]
  NwcIO --> NwcIOScene["NwcIO.Scene"]
  DwgIO --> DwgIOScene["DwgIO.Scene.Adapter"]
  PclIO --> PclIOScene["PclIO.Scene"]
  PlaIO -.-> PlaIOScene["PlaIO.Scene (source preview)"]

  IfcIOScene --> IOScene["IOScene<br/>scene model + JSON"]
  RvtIOScene --> IOScene
  TdbIOScene --> IOScene
  NwcIOScene --> IOScene
  DwgIOScene --> IOScene
  PclIOScene --> IOScene
  PlaIOScene -.-> IOScene

  IOScene --> IOViewer["IOViewer + ioviewer CLI"]
  IOScene -.-> IOCoord["IOCoord (preview)"]
  IOScene -.-> IOSceneFormats["IOScene.Formats (preview)"]
  files[".glb / .obj / scene .json"] ---> IOViewer
  IOViewer --> html[".html viewer"]

  classDef rvt stroke:#F2A33A,stroke-width:3px
  classDef nwc stroke:#3B82F6,stroke-width:3px
  classDef ifcio stroke:#A855F7,stroke-width:3px
  classDef dwgio stroke:#38BDF8,stroke-width:3px
  classDef plaio stroke:#EC4899,stroke-width:3px
  classDef tdbio stroke:#22C55E,stroke-width:3px
  classDef pclio stroke:#2DD4BF,stroke-width:3px
  classDef viewer stroke:#06B6D4,stroke-width:3px
  classDef scene stroke:#10B981,stroke-width:3px
  classDef planned stroke-dasharray: 5 5
  class RvtIO rvt
  class NwcIO nwc
  class IfcIO ifcio
  class DwgIO,DwgIOScene dwgio
  class PlaIO,PlaIOScene plaio
  class TdbIO,TdbIOScene tdbio
  class PclIO,PclIOScene pclio
  class IOViewer viewer
  class IOScene scene
  class IOCoord,IOSceneFormats,PlaIOScene planned
```

Arrows show data flow. Solid arrows show released code. Dashed arrows mark preview or planned integrations. `IOCoord` and `IOScene.Formats` are optional packages in the IOScene repository. Each depends on IOScene, whose scene contract can be installed independently. `PlaIO.Scene` is a source preview on the PlaIO main branch and is not on NuGet. The `DwgIO.Scene.Adapter` package exposes the DWG-to-scene conversion; `DwgIO.Scene` also includes the compatibility export APIs.

| Piece | Status |
|:---|:---|
| IOScene | [Published on NuGet](https://www.nuget.org/packages/IOScene), stable from 0.1.0 |
| IfcIO.Scene, RvtIO.Scene, NwcIO.Scene | On NuGet with their engines: [IfcIO.Scene](https://www.nuget.org/packages/IfcIO.Scene), [RvtIO.Scene](https://www.nuget.org/packages/RvtIO.Scene) and [NwcIO.Scene](https://www.nuget.org/packages/NwcIO.Scene) |
| TdbIO.Scene | [Published on NuGet](https://www.nuget.org/packages/TdbIO.Scene), released with `TdbIO` |
| PclIO.Scene | [Published on NuGet](https://www.nuget.org/packages/PclIO.Scene), released with PclIO: one element per scan, point geometry in metres, scan properties as text |
| PlaIO.Scene | Source preview on the [PlaIO main branch](https://github.com/IOExtend/PlaIO/tree/main/src/PlaIO.Scene), not on NuGet; the released PlaIO reads no elements |
| IOViewer on IOScene | [Published on NuGet](https://www.nuget.org/packages/IOViewer); 0.3.0 was a breaking API change from 0.2.0 |
| `ioviewer` with `.ifc`, `.ifczip`, `.rvt` input | In IOViewer.Cli from 0.3.0; an error of the engine gives exit code 4 after the output is written. From 0.3.1, a `--serve` preview server that cannot start or fails gives exit code 5, whatever the input |
| Navisworks caches and point clouds in IOViewer | [IOViewer.Cli](https://www.nuget.org/packages/IOViewer.Cli) supports direct `.nwc` and supported point-cloud input (e.g. `.e57`, `.las`, `.rcs`); the library accepts a scene from its adapter |
| `ioviewer` with `.rfa` and `.nwd` input | On the IOViewer main branch, not in a release yet |
| DwgIO.Scene | [Published on NuGet](https://www.nuget.org/packages/DwgIO.Scene) with DwgIO; scene conversion and compatibility export APIs |
| Scene formats | [Preview on NuGet](https://www.nuget.org/packages/IOScene.Formats) with GLB and OBJ import and export |
| IOCoord | [Preview on NuGet](https://www.nuget.org/packages/IOCoord) with clash checks, measuring, grids, revision comparison and BCF 2.1 export |

A Revit model, IFC model, Navisworks cache or supported point cloud becomes a viewer in one step: `ioviewer project.rvt -o viewer.html` (or `model.ifc`, `model.nwc`, `scan.e57`). You can also export a scene first, for example `nwcio model.nwc --scene model.scene.json`, then `ioviewer model.scene.json -o viewer.html`. For DWG use `dwgio drawing.dwg drawing.html --mode 2d`.

**Versioning.** In 0.x a patch release adds or fixes and a minor release may break. A dependent references one IOScene line as `[0.N.0, 0.N+1.0-0.0)` (nuget.org refuses the shorter bound `-0` in a dependency), and an adapter pins its engine as `[X.Y.Z]`. Releases go in order: IOScene, then the engines with their adapters, then IOViewer.

---

## Architectural Principles

1. **Pure Managed .NET**:
   - No bundled or separately installed native libraries. RvtIO uses operating-system APIs to identify file aliases such as hard links.
   - Targets .NET 8 and .NET 10; the engine and viewer READMEs list Windows, Linux, and macOS as supported, except TdbIO's, which states that it uses no Windows-only APIs and whose CI runs on all three.
2. **No Proprietary SDK Dependencies**:
   - Works without Autodesk Revit, Autodesk Navisworks, AutoCAD, Archicad, Tekla Structures, or their APIs.
3. **Clean-Room Specification**:
   - Written independently from format analysis, ISO/buildingSMART standards, and documented specifications.
   - No decompiled or leaked source, no vendor headers or SDKs. The few open-source components, such as OpenMcdf and SharpZipLib in RvtIO and three.js in IOViewer pages, are listed in that repository's `THIRD-PARTY-NOTICES.md`.
4. **Stated Scope**:
   - Each README states what is not read or written, and the tested version range where one is known (TdbIO lists its tested Tekla versions in `docs/versions.md`); IfcIO and NwcIO also list their frozen features.

---

## Quick Start

### Installation

Install any of the libraries via the .NET CLI:

**Autodesk Revit engine**<br>
`dotnet add package RvtIO`

**Autodesk Navisworks engine**<br>
`dotnet add package NwcIO`

**buildingSMART IFC engine**<br>
`dotnet add package IfcIO`

**Autodesk DWG engine**<br>
`dotnet add package DwgIO`

**Archicad project container reader**<br>
`dotnet add package PlaIO`

**Tekla Structures file reader**<br>
`dotnet add package TdbIO`

**Point cloud engine**<br>
`dotnet add package PclIO`

**Neutral scene model**<br>
`dotnet add package IOScene`

**Scene adapters: an engine's model as an IOScene scene**<br>
`dotnet add package IfcIO.Scene`<br>
`dotnet add package RvtIO.Scene`<br>
`dotnet add package NwcIO.Scene`<br>
`dotnet add package DwgIO.Scene`<br>
`dotnet add package TdbIO.Scene`<br>
`dotnet add package PclIO.Scene`

**Standalone WebGL/HTML viewer generator**<br>
`dotnet add package IOViewer`

### Global CLI Tools

Every engine and the viewer ship a command line tool for CI/CD scripting; IOScene is a library only:

**Install the CLI tools globally**<br>
`dotnet tool install --global RvtIO.Cli`<br>
`dotnet tool install --global NwcIO.Cli`<br>
`dotnet tool install --global IfcIO.Cli`<br>
`dotnet tool install --global DwgIO.Cli`<br>
`dotnet tool install --global PlaIO.Cli`<br>
`dotnet tool install --global TdbIO.Cli`<br>
`dotnet tool install --global PclIO.Cli`<br>
`dotnet tool install --global IOViewer.Cli`

**Export a Revit project to IFC**<br>
`rvtio project.rvt project.ifc`

**Convert a Navisworks model to binary glTF**<br>
`nwcio model.nwc model.glb`

**Run clash detection over a folder of Navisworks models with BCF output**<br>
`nwcio ./models --clash-bcf clashes.bcfzip --clash-tolerance 0.01`

**Inspect an IFC model**<br>
`ifcio info Building.ifc --report`

**Inspect a DWG drawing**<br>
`dwgio inspect drawing.dwg`

**Inspect an Archicad project file**<br>
`plaio info project.pln`

**Inspect a Tekla Structures model database**<br>
`tdbio info model.db1`

**Inspect a point cloud and export a decimated XYZ**<br>
`pclio info scan.e57`<br>
`pclio export scan.e57 scan.xyz --step 10`

**Generate a standalone HTML viewer from a GLB model**<br>
`ioviewer model.glb -o viewer.html`

**Or straight from a Revit, IFC, Navisworks cache or point-cloud model**<br>
`ioviewer project.rvt -o viewer.html`<br>
`ioviewer model.nwc -o navisworks.html`<br>
`ioviewer scan.e57 -o scan.html`

**Export an AutoCAD-style 2D drawing viewer with DwgIO.Cli**<br>
`dwgio drawing.dwg drawing.html --mode 2d`

---

## Security & Clean-Room Governance

- All repositories in the **IOExtend** organization follow a clean-room policy.
- Repositories contain **no confidential customer models, vendor files, or proprietary binaries**.
- Tests that need real model files (RvtIO, NwcIO, DwgIO, PlaIO, TdbIO, PclIO) read them from a local folder named by a `*_TEST_FILES` environment variable. CI does not set it, so those tests are skipped there.
- Every public code repository has a `SECURITY.md`. Report vulnerabilities through GitHub private vulnerability reporting (the repository's **Security** tab, **Report a vulnerability**). Please do not open a public issue for a security problem.

---

<div align="center">
  <sub>Each project is released under the MIT License; see the LICENSE file in its repository. Trademarks belong to their respective owners.</sub>
</div>

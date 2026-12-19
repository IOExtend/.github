![IOExtend](./overview.svg)

**BIM, CAD and point clouds for .NET** &nbsp; [![IOExtend NuGet downloads][dl-IOExtend]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md)

Read and convert files without installing the original design software. Use the .NET 8 and 10 libraries or run the CLI tools on Windows, Linux and macOS.

## Find your file format

| Files and projects | Downloads |
|:---|:---:|
| `RVT` `RFA` &nbsp; **[RvtIO](https://github.com/IOExtend/RvtIO)** · Read Revit elements and parameters. Export IFC, GLB or CSV. | [![NuGet downloads for RvtIO][dl-RvtIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#rvtio) |
| `NWC` `NWD` `NWF` &nbsp; **[NwcIO](https://github.com/IOExtend/NwcIO)** · Inspect Navisworks hierarchies, meshes and properties. | [![NuGet downloads for NwcIO][dl-NwcIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#nwcio) |
| `IFC` `IFCZIP` &nbsp; **[IfcIO](https://github.com/IOExtend/IfcIO)** · Read and write IFC2x3 and IFC4. Check models against IDS. | [![NuGet downloads for IfcIO][dl-IfcIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#ifcio) |
| `DWG` &nbsp; **[DwgIO](https://github.com/IOExtend/DwgIO)** · Read AutoCAD entities. Export SVG or a 2D HTML drawing. | [![NuGet downloads for DwgIO][dl-DwgIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#dwgio) |
| `PLN` `PLA` `BIMx` &nbsp; **[PlaIO](https://github.com/IOExtend/PlaIO)** · Read Archicad elements and grids, or extract a BIMx cover. | [![NuGet downloads for PlaIO][dl-PlaIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#plaio) |
| `DB1` `DB2` `NC1` &nbsp; **[TdbIO](https://github.com/IOExtend/TdbIO)** · Inspect Tekla Structures parts, assemblies and NC files. | [![NuGet downloads for TdbIO][dl-TdbIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#tdbio) |
| `E57` `LAS` `LAZ` `RCS` &nbsp; **[PclIO](https://github.com/IOExtend/PclIO)** · Stream point clouds and convert scans. [Format support](https://github.com/IOExtend/PclIO/blob/main/docs/format-support.md). | [![NuGet downloads for PclIO][dl-PclIO]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#pclio) |
| `Scene JSON` &nbsp; **[IOScene](https://github.com/IOExtend/IOScene)** · Share geometry, properties and viewpoints across tools. | [![NuGet downloads for IOScene][dl-IOScene]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#ioscene) |
| `GLB` `OBJ` `IFC` `RVT` &nbsp; **[IOViewer](https://github.com/IOExtend/IOViewer)** · Build an interactive 3D viewer in one offline HTML file. | [![NuGet downloads for IOViewer][dl-IOViewer]](https://github.com/IOExtend/.github/blob/nuget-stats/README.md#ioviewer) |

<details>
<summary>Docs, packages and releases</summary>

- **RvtIO** · [Docs](https://ioextend.github.io/RvtIO/) · [NuGet](https://www.nuget.org/packages/RvtIO) · [CLI](https://www.nuget.org/packages/RvtIO.Cli) · [Scene](https://www.nuget.org/packages/RvtIO.Scene) · [Releases](https://github.com/IOExtend/RvtIO/releases)
- **NwcIO** · [Docs](https://ioextend.github.io/NwcIO/) · [NuGet](https://www.nuget.org/packages/NwcIO) · [CLI](https://www.nuget.org/packages/NwcIO.Cli) · [Scene](https://www.nuget.org/packages/NwcIO.Scene) · [Releases](https://github.com/IOExtend/NwcIO/releases)
- **IfcIO** · [Docs](https://ioextend.github.io/IfcIO/) · [NuGet](https://www.nuget.org/packages/IfcIO) · [CLI](https://www.nuget.org/packages/IfcIO.Cli) · [Scene](https://www.nuget.org/packages/IfcIO.Scene) · [Releases](https://github.com/IOExtend/IfcIO/releases)
- **DwgIO** · [Docs](https://ioextend.github.io/DwgIO/) · [NuGet](https://www.nuget.org/packages/DwgIO) · [CLI](https://www.nuget.org/packages/DwgIO.Cli) · [Scene](https://www.nuget.org/packages/DwgIO.Scene.Adapter) · [Releases](https://github.com/IOExtend/DwgIO/releases)
- **PlaIO** · [Docs](https://ioextend.github.io/PlaIO/) · [NuGet](https://www.nuget.org/packages/PlaIO) · [CLI](https://www.nuget.org/packages/PlaIO.Cli) · [Scene](https://www.nuget.org/packages/PlaIO.Scene) · [Releases](https://github.com/IOExtend/PlaIO/releases)
- **TdbIO** · [Docs](https://ioextend.github.io/TdbIO/) · [NuGet](https://www.nuget.org/packages/TdbIO) · [CLI](https://www.nuget.org/packages/TdbIO.Cli) · [Scene](https://www.nuget.org/packages/TdbIO.Scene) · [Releases](https://github.com/IOExtend/TdbIO/releases)
- **PclIO** · [Docs](https://ioextend.github.io/PclIO/) · [NuGet](https://www.nuget.org/packages/PclIO) · [CLI](https://www.nuget.org/packages/PclIO.Cli) · [Scene](https://www.nuget.org/packages/PclIO.Scene) · [Releases](https://github.com/IOExtend/PclIO/releases)
- **IOScene** · [Docs](https://github.com/IOExtend/IOScene/blob/main/docs/contract.md) · [NuGet](https://www.nuget.org/packages/IOScene) · [Formats](https://www.nuget.org/packages/IOScene.Formats) · [IOCoord](https://www.nuget.org/packages/IOCoord) · [Releases](https://github.com/IOExtend/IOScene/releases)
- **IOViewer** · [Docs](https://ioextend.github.io/IOViewer/) · [NuGet](https://www.nuget.org/packages/IOViewer) · [CLI](https://www.nuget.org/packages/IOViewer.Cli) · [Releases](https://github.com/IOExtend/IOViewer/releases)

Scene adapters convert models to [IOScene](https://github.com/IOExtend/IOScene). For legacy DWG exports, see [DwgIO.Scene](https://www.nuget.org/packages/DwgIO.Scene). **IOScene.Formats** and **IOCoord** are preview packages.

</details>

## From Revit to HTML

1. Install the viewer with the .NET 10 SDK using `dotnet tool install --global IOViewer.Cli`.
2. In your model folder, run `ioviewer model.rvt -o viewer.html`.
3. Open `viewer.html` in a browser to explore the model offline.

The [CLI](https://github.com/IOExtend/IOViewer#command-line) also accepts IFC, RFA, NWC, NWD and supported point clouds.

**Browser tools** · [IOExtend.Web](https://github.com/IOExtend/IOExtend.Web) processes RVT, RFA and NWC files locally.

---

[MIT license](https://github.com/IOExtend/.github/blob/main/LICENSE) · [Clean-room contributions](https://github.com/IOExtend/.github/blob/main/CONTRIBUTING.md) · [Report a security issue](https://github.com/IOExtend/.github/blob/main/SECURITY.md)

[dl-IOExtend]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IOExtend&label=NuGet%20downloads&style=flat-square&color=004880&logo=nuget
[dl-RvtIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.RvtIO&label=&style=flat-square&color=F2A33A&logo=nuget
[dl-NwcIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.NwcIO&label=&style=flat-square&color=3B82F6&logo=nuget
[dl-IfcIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IfcIO&label=&style=flat-square&color=A855F7&logo=nuget
[dl-DwgIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.DwgIO&label=&style=flat-square&color=38BDF8&logo=nuget
[dl-PlaIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.PlaIO&label=&style=flat-square&color=EC4899&logo=nuget
[dl-TdbIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.TdbIO&label=&style=flat-square&color=22C55E&logo=nuget
[dl-PclIO]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.PclIO&label=&style=flat-square&color=2DD4BF&logo=nuget
[dl-IOScene]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IOScene&label=&style=flat-square&color=10B981&logo=nuget
[dl-IOViewer]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FIOExtend%2F.github%2Fnuget-stats%2Fdownloads.json&query=%24.totals.IOViewer&label=&style=flat-square&color=06B6D4&logo=nuget

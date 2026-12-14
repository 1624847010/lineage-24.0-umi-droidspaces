# 小米 10（umi）RisingOS 9.0 · Droidspaces + ReSukiSU

本仓库为小米 10（`umi`）的 RisingOS 9.0 Android 17 构建支持 Droidspaces 和 ReSukiSU 的 Linux 4.19.325 内核。镜像对应 `RisingOS-9-261208-1307-GAPPS-COMMUNITY-umi.zip`。

## 下载与校验

两个文件均为 128 MiB 的原始 Boot 分区镜像，可从同一个 [GitHub Release](https://github.com/1624847010/lineage-24.0-umi-droidspaces/releases/tag/umi-risingos-9-261208-build5) 下载。

| 镜像 | 用途 | SHA-256 |
| --- | --- | --- |
| [`boot-droidspaces-resukisu-umi.img`](https://github.com/1624847010/lineage-24.0-umi-droidspaces/releases/download/umi-risingos-9-261208-build5/boot-droidspaces-resukisu-umi.img) | Droidspaces + ReSukiSU 内核 | `023641a6fd92498d0df21335298c77c8776922f20a8069cc4c49f549054fe386` |
| [`boot-stock-risingos-9-261208-umi.img`](https://github.com/1624847010/lineage-24.0-umi-droidspaces/releases/download/umi-risingos-9-261208-build5/boot-stock-risingos-9-261208-umi.img) | 从对应 ROM ZIP 提取的原始 Boot，用于回退 | `13fd73177416bc0dfac603a47479667fb54d7a00c0e669d2e575ca7da6ee27ac` |

Windows 下可运行 `Get-FileHash -Algorithm SHA256 -LiteralPath .oot-droidspaces-resukisu-umi.img` 检查下载内容。

## 刷入与回退

1. 确认设备为 `umi`，且已运行上面列出的 ROM。在 TWRP 中备份当前 **Boot**。如果当前使用 APatch 或 Magisk，自己的备份可用于恢复原有 Root 状态。
2. 将下载并校验过的镜像放到 TWRP 可读取的位置。如果 TWRP 无法解密内置存储，可在 Recovery 模式下执行 `adb push boot-droidspaces-resukisu-umi.img /tmp/`。
3. 在 TWRP 点 **安装 → 刷入镜像**，选择新镜像和 **Boot（启动）** 分区，刷入后重启系统。无需清除数据。
4. 开机后打开 [ReSukiSU Manager v4.2.0-rc3（arm64-v8a）](https://github.com/Baka-SU/BakaSU/releases/download/v4.2.0-rc3/ReSukiSU_v4.2.0-rc3_35171-arm64-v8a-release.apk)，确认识别到内核并给 [Droidspaces 7.5.0](https://github.com/ravindu644/Droidspaces-OSS/releases/tag/v7.5.0) 授权。随后运行 Droidspaces 的 **Requirements → Check Requirements**。

要回退，可在 TWRP 将表中的原始镜像刷回 **Boot**，恢复 ROM 原有内核。要恢复先前的 APatch 或 Magisk 状态，刷回自己备份的修补版 Boot。

## 验证范围

- 第 5 次构建使用内核版本 `4.19.325-cip131-st15-perf` 和 ReSukiSU 内核版本码 `35157`。重新打包时保留了原 ROM 的 ramdisk 和 DTB。
- 这版内核在小米 10 上已正常启动。原 ROM 的 `gspca_main.ko`、`rmnet_perf.ko` 和 `rmnet_shs.ko` 共 246 项符号版本校验全部通过，两个 `rmnet` 模块已在设备上确认加载。USB 摄像头及 Droidspaces 容器启动未做独立实测。
- 为保留原 ROM 的模块接口，此构建关闭了 nftables、IPv6 NAT、macvlan、用户命名空间和部分 cgroup 控制器选项。对应的容器功能受限。

## 构建与源码

在仓库的 **Actions → Build umi kernel for Droidspaces → Run workflow** 运行构建。工作流应用本仓库的 IPC 兼容补丁，并使用 [原 ROM 模块校验清单](vendor-module-abi.json) 检查新内核。通过后上传内核 `Image` 和诊断文件。要刷入 TWRP，需将 `Image` 重新打包为对应 ROM 的 Boot 镜像。

- [第 5 次构建与诊断产物](https://github.com/1624847010/lineage-24.0-umi-droidspaces/actions/runs/49304190138)
- [RisingOS 9.0 XDA 发布帖](https://xdaforums.com/t/rom-android-17-unofficial-gapps-umi-risingos-revived-9-0-xiaomi-edition-12-08-2026.4801639/)
- [ErPabli 内核源码 522f9953c10e（GPL-2.0）](https://github.com/ErPabli/android_kernel_xiaomi_sm8250_los/tree/522f9953c10e67c3da5d036c8ae21fa9bd2b2202)
- [Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) · [ReSukiSU 内核子模块 3d1185d8](https://github.com/Baka-SU/BakaSU/tree/3d1185d878a856ea6435799b436b3d3ec510da76)

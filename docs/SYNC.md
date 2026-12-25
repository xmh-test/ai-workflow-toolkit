# 同步上游与维护本地改动

所有命令从工程根目录运行。默认上游为 [cursor/plugins](https://github.com/cursor/plugins) 的 `main`，只封装 `pstack/`。本地版本与上游版本分别维护。同步不会自动安装插件、运行上游脚本、写入现有插件缓存或推送仓库。

## 1　查看差异

```sh
python3 tools/upstream.py verify
python3 tools/build.py --check
python3 tools/upstream.py check
```

`verify` 离线检查 [锁文件](../upstream.lock.json)、快照校验和、两份上游版本声明与文件数量。`check` 联网读取主分支，输出完整候选提交、目录对象与新增、删除、修改路径。同一仓库的其他插件也会推进主分支。若 pstack 目录差异为零，可以保持原锁定版本。

## 2　建立候选副本

将第一行的占位符替换为上一步确认的完整 40 位提交标识。目的目录必须是当前工程外尚不存在的目录。

```sh
REV=替换为已核对的完整提交标识
python3 tools/upstream.py stage --ref "$REV" --dest ../ai-workflow-next
cd ../ai-workflow-next
python3 tools/upstream.py verify
python3 tools/build.py
```

已有可信的上游本地仓库时，在 `check` 或 `stage` 后加 `--repo 本地仓库路径`。指定镜像时默认用其 HEAD，来源身份由维护者核实。远端快照直接从固定提交的 Git 对象构造。SHA-256 用于检出快照意外变化，不能替代对来源身份的核实。

候选目录包含新的上游快照和原有的 `src/`、`tools/`、`tests/`、README、同步手册、插件库配置及忽略规则。其他自行增加的根目录文件应留在原工程并通过版本差异单独合并。旧目录不被写入。许可证有变化时停止生成，先单独审核。`REVIEW.txt` 记录全部差异路径，`REVIEW.diff` 给出主要文本文件的逐行变化，其他资源以快照为准。

## 3　处理冲突与差异

| 变化 | 维护位置和处理方法 |
|---|---|
| 上游新增或删除技能、流程 | 更新 `src/catalog.csv`，明确工具条件和改动说明。流程要同步添加或移除 `src/playbooks/对应名称.md` |
| 原文技能正文更新 | 核对权限、软件、命令、链接和运行时假设。未加适配的正文会从快照读取 |
| 已适配技能变动 | 对照差异，人工合入 `src/adapters/技能名.md`，保留本地决策。原版不会覆盖同名适配 |
| 流程更新 | 逐个对照 `src/playbooks/`，尤其核对授权、工具和真实验证 |
| 配套脚本或参考资料更新 | 检查 `tools/build.py` 的 `ship` 选择规则、依赖、执行位与下载行为。`bundled-assets` 表示随包资源集发生变化 |
| 本地要定制某个原文技能 | 在 `src/adapters/` 增加同名 Markdown 正文，不放 YAML。描述和条件在清单维护 |
| 插件发版 | 更新 `src/manifest.json` 的本地版本，必要时同步说明与用例。上游版本始终从锁文件读取 |

[源表](../src/catalog.csv) 的 `purpose` 控制入口说明。`level`、`needs`、`upstream`、`probes` 仅用于 CSV 清单和按需查询。`change` 记录相对上游的改动，正文完全一致时可留空。对原文补充执行提示的逻辑在 `tools/build.py` 的 `render_row` 和 `NOTES`。构建时按正文实际差异分类，重新生成 `docs/tools.csv` 与安装目录的 `TOOLS.csv`，两份内容相同。同步时也要核对 [未注册组件附表](../src/extras.csv)。

`src/reviewed.json` 对上游每个技能、流程和随包资源集分别留有校验值。首次构建列出需要审查的键名并停止。只在核对后传入本次变化的完整键名集合，例如仅有 reflect 和 eval 发生变化时执行以下命令。

```sh
python3 tools/build.py --accept reflect eval
python3 tools/build.py --check
python3 -m unittest discover -s tests -v
```

没有待审变化时直接执行 `python3 tools/build.py`。不要把尚未核对的变更批量标为已审。生成器将检测意外的手工修改和未登记的插件文件。若有提示，先将变更备份并迁移至 `src/`，在干净的候选目录构建。

## 4　验收、替换和回退

先在隔离的 Codex 配置目录测试安装，确认技能列表、命令和适配后的工具要求。对会改变 AI 行为的修改，选择一个典型任务和一个应跳过的对照，在匹配的模型与输入下比较实际产物。需要时用 `$ai-workflow-toolkit:poteto-mode 使用 eval 流程`。不要在真实外部服务中试跑未经授权的写入。

核验新旧目录差异，保留本地自定义文件和原有版本历史。通过后把审核过的候选文件更新到原项目位置，按本地插件库的安装方式更新并确认实际版本。仅替换源文件不会证明缓存已更新。回退时恢复上一版源码、锁文件、快照及对应构建结果，在插件管理中重新选择上一版并核对。原目录保留至验证完成。

## 常用维护命令

```sh
python3 tools/doctor.py --level 平台
python3 tools/package.py ../ai-workflow-toolkit-release.zip
```

打包器仅收录维护源、受控文档、上游快照与已验证的插件构建，不包含版本库元数据、临时记录或安装缓存。目标文件必须尚不存在。

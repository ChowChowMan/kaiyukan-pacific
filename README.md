# 大阪海游馆 · 太平洋水槽 | Kaiyukan Pacific

大阪海游馆我去过好多次。隔着玻璃看鲸鲨的时候，我总想跟过去看看，转过那个弯，它会游到哪里？

我把最喜欢的太平洋水槽做成了一个可以在浏览器里逛的 3D 水族馆。点一条鱼，镜头就会跟着它走。

[在线参观](https://chowchowman.github.io/kaiyukan-pacific/) · [玩法指南](GUIDE.md) · [制作笔记](BUILD.md) · [下载完整站点及 Skills](https://github.com/ChowChowMan/kaiyukan-pacific/archive/refs/heads/main.zip)

## 第一次来，可以试试这三件事

1. **跟鲸鲨游一圈**　点「进入水槽」→「潜入水中」，直接点鲸鲨。错过了也可以在「生物典藏」里搜鲸鲨，顺便比比自己的身高。
2. **等小鱼靠近**　结束跟随，打开「指尖绘光」。快速划过鱼群，再把手指停在附近，看看它们的反应。
3. **带走一张明信片**　在「美术馆」里进「水墨海」，选「落墨」，画一笔、长按盖章。在绘画状态点「留影」，就能把同一瞬间的五种画面存成一张组图。

拖动环顾，滚轮或双指缩放。电脑上按 H 隐藏界面，空格暂停，R 复位。收藏只保存在当前浏览器，喜欢的图记得下载。

## 玻璃窗后面

两条鲸鲨各有一条路线。为了让它们在直道和弯道上游得自然，每圈分成 2,048 段，按段长和目标速度计算经过时间。小鱼则会预判接下来 1.65 秒内与鲸鲨的距离，提前让路。

水墨海、敦煌海和星海里的鱼共用一套运动数据。生成「一笔五景」时，程序固定相机、鱼群姿势和笔迹，再分别绘制五次。可以对照看看，每一幅里那条鱼都游到了哪里。

## 资产从哪里来

我用个人账户的积分在 Meshy 生成生物模型，生成时选择了「私有」。五个艺术展厅的 21 种艺术展景和站内音频由我使用 GPT-6.3 Astra 生成。Astra 也辅助了编程，Three.js 负责实时渲染。

| 资产 | 仓库中的文件 | 对外使用 |
| --- | --- | --- |
| 生物模型 | [43 个主模型](docs/assets-lite/) 和 [42 个低细节版本](docs/assets-lite/lod/) | 作者有权许可的部分按 CC BY-NC 4.0 分享 |
| 艺术展景 | [展景图版](docs/previews/plates/)，另含原景对照 water.jpg | 同上 |
| 站内音频 | [6 个 WAV 文件](docs/audio/) | 同上 |

「私有」描述的是生成时在 Meshy 上选择的设置。本仓库公开了运行所需的模型文件，使用和改编时请遵守[分项许可](LICENSE.md)。

## 关于这个项目

个人非官方作品。复刻范围为大阪海游馆的太平洋水槽，五个数字艺术展厅为原创。生物典藏收录 43 种生物，实际在展情况请以馆方公布的信息为准。

本页用于展示作品和收集反馈。完整开发工程及模型源文件未随附。遇到加载或显示问题，欢迎在 Issues 留下设备型号、浏览器和出现问题的操作步骤。


## 本地运行与复现

下载仓库并解压，在包含 README.md 的目录使用 Python 3.9+ 执行以下命令。只用标准库。

```sh
python verify.py
python -m http.server 8765 --bind 127.0.0.1 --directory docs
```

打开 http://127.0.0.1:8765/ ，按 Ctrl+C 停止。直接双击 HTML 会影响模型加载。自行部署时只发布 docs 的内容，保留目录结构。

- [运行与故障排查 Skill](skills/pacific-preview/SKILL.md) 用于校验成品、预览和测试子路径部署。
- [水槽重建 Skill](skills/pacific-rebuild/SKILL.md) 用于参考制作笔记分步重建鱼群运动、跟随与绘画。可以直接把对应 SKILL.md 交给编程助手并指定仓库根目录。
- [运行资产](docs/assets-lite/) 包括 85 个 GLB 文件和 Draco 解码器。图版、光照、音效见 docs 下的 previews、surfaces、lighting、audio。模型编号不等同于物种数量。

第三方素材和软件请查阅[来源与署名](docs/sources.html)及 [vendor](docs/vendor/)。公开展示不代表所有素材都可以任意再分发。制作笔记中的 src 路径仅用于说明原工程结构。


## 使用许可 · Licensing

| 内容 | 许可 |
| --- | --- |
| 自有代码与复现 Skills / Code and Skills | [MIT](LICENSE-MIT.txt) |
| 作者有权许可的原创模型、贴图、美术和音频 / Original creative assets | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| 第三方软件与素材 / Third-party works | [各自许可及署名](docs/sources.html) |

[分项许可与署名示例 · Full terms and attribution](LICENSE.md)。如需将整个水族馆用于商业项目，请单独核对资产权限。

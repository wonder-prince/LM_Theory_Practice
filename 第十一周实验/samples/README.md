# 第十一周实验素材

仓库包含课堂图片和小型音频样例。视频文件保留在原实验电脑，不上传到 GitHub，克隆仓库后需自行准备。

## 准备视频

可以从原始实验资料复制短视频到本目录，或自备画面变化清楚的 5～10 秒短视频，建议分辨率为 640×360 或更低。网页可直接上传本地视频，无需固定文件名。

命令行默认视频任务使用 `samples/sequence_silent.mp4`。准备该文件后，在第十一周目录运行：

```powershell
python -s .\classroom\run_lab.py --lab video
```

也可以指定任意本地视频路径：

```powershell
python -s .\classroom\run_lab.py --lab video --input .\samples\my_video.mp4
```

程序固定均匀抽取六帧，不读取音轨。可用依次出现不同颜色或依次移动物体的视频核验时序；比较时记录真实输入和事件顺序。

## 文件归档

本目录的 MP4、MOV、MKV、AVI、WebM 已加入根目录 `.gitignore`。在本机复制这些文件不影响运行，但它们不会随 Git 提交上传；实验输出另存于本周 `outputs/`，也需自行归档。

# 网站生成脚本备份

这个文件夹里是生成 index.html 的全部源文件。

在新的对话里恢复：
1. 克隆本仓库
2. `mkdir -p /tmp/gen /home/claude/sanskrit-site && cp _gen/* /tmp/gen/`
3. `cd /tmp/gen && python3 page.py`，生成 /home/claude/sanskrit-site/index.html
4. 复制到仓库根目录，提交并推送

改动的规则：Key Learning 改 keylearn.py，错题集改 errors.py（新错误在前）。

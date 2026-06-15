# GitHub 上传指南

建议把项目放到英文路径，例如：

```text
C:\projects\rag-eval-lab
```

不要放在中文路径里操作 Git，Windows CMD 里可能出现乱码或输出错误。

## 首次上传

```bash
cd /d C:\projects\rag-eval-lab
git init
git config --global user.name "wuzhoulin0-crypto"
git config --global user.email "289885043+wuzhoulin0-crypto@users.noreply.github.com"
git config --global core.quotepath false
git add .
git commit -m "init rag evaluation lab"
git branch -M main
git remote add origin https://github.com/wuzhoulin0-crypto/rag-eval-lab.git
git push -u origin main
```

## 后续更新

```bash
git status
git add .
git commit -m "update rag evaluation lab"
git push
```

## 不要上传

- `.venv/`
- `.env`
- `__pycache__/`
- `*.pyc`
- 真实 API Key
- 真实业务数据

import os
import subprocess
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))

raw = subprocess.check_output(
    ["git", "credential", "fill"],
    input=b"protocol=https\nhost=github.com\n\n",
).decode("utf-8", errors="ignore")
token = ""
for line in raw.splitlines():
    if line.startswith("password="):
        token = line.split("=", 1)[1]
        break
if not token:
    sys.exit("未找到 GitHub 登录态，请先在本机登录 GitHub。")

subprocess.check_call(["git", "add", "-A"])
if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
    print("没有需要提交的改动。")
else:
    subprocess.check_call([
        "git", "-c", "user.name=yllnb",
        "-c", "user.email=yllnb@users.noreply.github.com",
        "commit", "-m", "update site",
    ])

url = f"https://x-access-token:{token}@github.com/yllnb/yllnb.github.io.git"
subprocess.check_call(["git", "-c", "credential.helper=", "push", url, "main:main"])
print("推送完成，约 1 分钟后刷新 https://yllnb.github.io/")

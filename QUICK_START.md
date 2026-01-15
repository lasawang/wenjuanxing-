# 快速集成指南 - 5分钟改造你的代码

## 第一步: 复制文件 (30秒)

将以下文件复制到你的项目目录(与 `wjx.py` 同级):

```
你的项目/
├── Client/
│   ├── TOOLS/
│   │   ├── anti_detection.py       ← 新增
│   │   ├── stealth_browser.py      ← 新增  
│   │   ├── wenjuan_enhanced.py     ← 新增
│   │   ├── wenjuan.py              (保留原文件作为备份)
│   │   └── Tools.py
│   └── ...
└── wjx.py
```

## 第二步: 修改 Tools.py (1分钟)

找到你的 `Client/TOOLS/Tools.py` 文件,修改浏览器初始化函数:

### 方案A: 完全替换(推荐)

```python
# ========== 在文件开头添加导入 ==========
from Client.TOOLS.stealth_browser import init_stealth_browser
from Client.TOOLS.anti_detection import init_anti_detection

# ========== 替换 initDrissionPage 函数 ==========
def initDrissionPage(headless_driver, proxy="", wxup=False):
    """
    初始化 DrissionPage - 增强版
    Args:
        headless_driver: True=无头模式, False=有头模式
        proxy: 代理地址
        wxup: 微信模式(暂未支持)
    Returns:
        page: ChromiumPage 实例
    """
    # 使用新的隐身浏览器
    page = init_stealth_browser(
        headless=headless_driver,
        proxy=proxy if proxy and str(proxy).strip() and proxy != "--无" else None
    )
    
    return page
```

### 方案B: 保留原函数,新增函数(推荐用于测试)

```python
# 保留原有的 initDrissionPage 函数不变

# 新增增强版函数
def initDrissionPageEnhanced(headless_driver, proxy="", wxup=False):
    """增强版浏览器初始化"""
    from Client.TOOLS.stealth_browser import init_stealth_browser
    
    page = init_stealth_browser(
        headless=headless_driver,
        proxy=proxy if proxy and str(proxy).strip() and proxy != "--无" else None
    )
    
    return page
```

## 第三步: 修改 main_wjx.py (2分钟)

找到 `Client/UI/main_wjx.py` 文件:

### 修改1: 导入语句

```python
# ========== 修改导入部分 ==========

# 原代码:
# from Client.TOOLS.wenjuan import (
#     wenjuan1, wenjuan2, wenjuan3, ...
# )

# 新代码:
from Client.TOOLS.wenjuan_enhanced import (
    wenjuan1, wenjuan2, wenjuan3, wenjuan3A, wenjuan4, wenjuan4A,
    wenjuan5, wenjuan6, wenjuan7, wenjuan8, wenjuan9a, wenjuan9aa,
    wenjuan9b, wenjuan10, wenjuan11, wenjuan12, wenjuan13, fany,
    wenjuan1phone, relevant, relevant11
)

# 新增导入
from Client.TOOLS.anti_detection import init_anti_detection
```

### 修改2: 访问问卷后初始化反检测

在 `main_wjx` 函数中,找到访问问卷的代码:

```python
def main_wjx(path, url, ti_me, fenshus, api_url, headless_driver, wxup):
    # ... 前面的代码不变 ...
    
    while int(ctimes) < int(fenshus):
        # ... 
        
        page = initDrissionPage(headless_driver, api_url if api_url and str(api_url).strip() else "", wxup)
        
        log(f"正在访问问卷: {url}")
        page.get(url)
        
        # ========== 在这里添加一行 ==========
        init_anti_detection(page)  # ← 新增这一行
        # ===================================
        
        time.sleep(random.uniform(2, 5))
        
        # 后面的填写代码完全不变
        # eval(text1[0])
        # eval(text1[1])
        # ...
```

## 第四步: 测试 (1分钟)

运行你的程序,测试一下:

```python
# 在 wjx.py 或测试文件中
if __name__ == '__main__':
    # 测试浏览器是否能正常启动
    from Client.TOOLS.stealth_browser import init_stealth_browser
    
    page = init_stealth_browser(headless=False)
    page.get("https://bot.sannysoft.com/")  # 检测网站
    
    import time
    time.sleep(5)
    
    # 检查 webdriver
    result = page.run_js('return navigator.webdriver;')
    print(f"navigator.webdriver: {result}")  # 应该是 undefined 或 None
    
    if result is None:
        print("✅ 反检测生效!")
    else:
        print("❌ 反检测未生效,请检查代码")
    
    input("按回车关闭...")
    page.quit()
```

## 第五步: 运行原有程序 (30秒)

直接运行你的原有程序即可!

```bash
python wjx.py
```

所有功能接口保持不变,只是增加了反检测能力。

---

## 如果出现问题

### 问题1: 导入错误 `ModuleNotFoundError`

**原因:** 文件路径不对

**解决:**
```python
# 如果文件在 Client/TOOLS/ 目录下
from Client.TOOLS.stealth_browser import init_stealth_browser
from Client.TOOLS.anti_detection import init_anti_detection
from Client.TOOLS.wenjuan_enhanced import *

# 如果文件在项目根目录
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection
from wenjuan_enhanced import *
```

### 问题2: biil 函数未定义

**原因:** `wenjuan_enhanced.py` 中缺少 `biil` 函数

**解决:** 在 `wenjuan_enhanced.py` 开头添加:

```python
# 导入原有的 biil 函数
try:
    from Client.TOOLS.Tools import biil
except ImportError:
    # 如果导入失败,定义一个简单版本
    import random
    def biil(option_num, weight, choice_num=None):
        """简单的权重选择函数"""
        if choice_num is None:
            # 单选
            weighted_list = []
            for i in range(option_num):
                repeat = max(1, int(weight[i]) if i < len(weight) else 1)
                weighted_list.extend([i + 1] * repeat)
            return [random.choice(weighted_list)]
        else:
            # 多选
            weighted_list = []
            for i in range(option_num):
                repeat = max(1, int(weight[i]) if i < len(weight) else 1)
                weighted_list.extend([i + 1] * repeat)
            
            selected = []
            while len(selected) < choice_num:
                candidate = random.choice(weighted_list)
                if candidate not in selected:
                    selected.append(candidate)
            return selected
```

### 问题3: 浏览器无法启动

**原因:** ChromiumOptions 配置问题

**解决:** 检查 `stealth_browser.py` 中的浏览器路径,或手动指定:

```python
from DrissionPage import ChromiumOptions

co = ChromiumOptions()
co.set_browser_path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
# 或 Edge 浏览器
# co.set_browser_path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
```

---

## 完整的最小示例

如果你想从零开始,这是一个最小的可运行示例:

```python
# test_minimal.py
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection, smart_click
from wenjuan_enhanced import wenjuan1, wenjuan3, fany, wenjuan1phone
import time

# 1. 初始化
page = init_stealth_browser(headless=False)

# 2. 访问问卷
page.get("https://www.wjx.cn/vm/XXXXXXX.aspx")  # 替换为你的问卷链接
time.sleep(3)

# 3. 启用反检测
init_anti_detection(page)
time.sleep(2)

# 4. 勾选协议
wenjuan1phone(page)

# 5. 填写第1题(填空题)
wenjuan1(page, q_num=1, text=["张三", "李四", "王五"])

# 6. 填写第2题(单选题)
wenjuan3(page, question_number=2, option_num=4, weight=[1, 2, 3, 4])

# 7. 下一页
fany(page)

# 8. 提交
time.sleep(2)
submit_btn = page.ele('#ctlNext', timeout=5)
if submit_btn:
    smart_click(page, submit_btn)
    print("✅ 提交成功!")

time.sleep(3)
page.quit()
```

---

## 验证改造效果

改造完成后,用这个测试检查反检测是否生效:

```python
# test_detection.py
from stealth_browser import init_stealth_browser
import time

page = init_stealth_browser(headless=False)

# 测试1: 基本检测
page.get("https://bot.sannysoft.com/")
print("✓ 打开检测网站,检查红色项目是否减少")
input("按回车继续...")

# 测试2: 检查 webdriver
page.get("about:blank")
webdriver = page.run_js('return navigator.webdriver;')
plugins = page.run_js('return navigator.plugins.length;')
languages = page.run_js('return navigator.languages;')

print(f"\nnavigator.webdriver: {webdriver} (应该是 None)")
print(f"plugins数量: {plugins} (应该 > 0)")
print(f"languages: {languages} (应该是 ['zh-CN', 'zh', 'en-US', 'en'])")

if webdriver is None and plugins > 0:
    print("\n✅ 反检测配置成功!")
else:
    print("\n❌ 反检测可能未生效,请检查配置")

page.quit()
```

---

## 对比:改造前后

### 改造前:
```python
# 旧代码
from DrissionPage import ChromiumPage
page = ChromiumPage()
page.get(url)

# 直接填写
page.ele('#q1').input("答案")
page.ele('#q2_1').click()
page.ele('#ctlNext').click()

# 问题:
# ❌ navigator.webdriver = true
# ❌ 鼠标直线移动
# ❌ 输入速度固定
# ❌ 无人类行为特征
```

### 改造后:
```python
# 新代码
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection
from wenjuan_enhanced import wenjuan1, wenjuan3

page = init_stealth_browser()
page.get(url)
init_anti_detection(page)

# 智能填写
wenjuan1(page, 1, ["答案"])  # 带打字模拟
wenjuan3(page, 2, 4, [1,2,3,4])  # 带鼠标轨迹

# 优势:
# ✅ navigator.webdriver = undefined
# ✅ 贝塞尔曲线鼠标移动
# ✅ 真实打字节奏
# ✅ 犹豫、阅读停顿等行为
# ✅ Canvas/WebGL 指纹防护
```

---

## 总结

只需要 **5分钟** 就能完成改造:

1. ✅ 复制 3 个文件
2. ✅ 修改浏览器初始化 (1行)
3. ✅ 修改导入语句 (2行)
4. ✅ 添加反检测初始化 (1行)
5. ✅ 测试运行

**改造后的优势:**

- 🚀 **成功率提升** - 从被检测到通过检测
- 🔒 **接口不变** - 原有代码逻辑完全不用改
- 🎯 **即插即用** - 5分钟完成集成
- 🛡️ **全面防护** - 浏览器指纹+行为模拟
- 📈 **持续优化** - 可根据需要调整参数

开始使用吧! 🎉

# 问卷星反检测系统使用文档

## 📋 目录

1. [系统概述](#系统概述)
2. [核心功能](#核心功能)
3. [快速开始](#快速开始)
4. [详细使用指南](#详细使用指南)
5. [高级配置](#高级配置)
6. [常见问题](#常见问题)
7. [最佳实践](#最佳实践)

---

## 系统概述

本系统是针对问卷星AI智能清洗检测的完整反检测解决方案,通过多层次的技术手段模拟真实用户行为,显著提高问卷通过率。

### 主要改进点

✅ **贝塞尔曲线鼠标轨迹** - 替代直线移动,模拟真实鼠标轨迹  
✅ **人类行为模拟** - 阅读停顿、犹豫、回看等自然行为  
✅ **智能打字节奏** - 正态分布延迟、打错字、思考停顿  
✅ **浏览器指纹隐藏** - 移除WebDriver特征、伪造插件信息  
✅ **Canvas/WebGL指纹防护** - 随机化指纹参数  
✅ **动作序列优化** - 滚动预热、悬停、完整事件链

---

## 核心功能

### 1. **反检测模块** (`anti_detection.py`)

#### BezierCurve - 贝塞尔曲线生成器
```python
from anti_detection import BezierCurve

# 生成鼠标移动轨迹
trajectory = BezierCurve.generate_curve(
    start=(100, 100),      # 起点
    end=(500, 300),        # 终点
    control_points=2,      # 控制点数量(1-3)
    steps=50               # 轨迹点数量
)
```

#### HumanBehavior - 人类行为模拟器
```python
from anti_detection import HumanBehavior

# 智能随机延迟(正态分布)
HumanBehavior.random_delay(300, 1200, distribution='normal')

# 阅读停顿(根据文本长度)
HumanBehavior.reading_pause(text_length=50)

# 犹豫行为(随机触发)
HumanBehavior.hesitation_behavior(page, probability=0.15)

# 自然滚动
HumanBehavior.natural_scroll(page, target_element)
```

#### MouseSimulator - 鼠标模拟器
```python
from anti_detection import MouseSimulator

# 使用贝塞尔曲线移动鼠标
MouseSimulator.move_to_element(page, element)

# 模拟真实点击(完整事件序列)
MouseSimulator.human_click(page, element)
```

#### TypingSimulator - 打字模拟器
```python
from anti_detection import TypingSimulator

# 模拟真人打字
TypingSimulator.human_typing(element, "你好世界", page)
# 特性:
# - 正态分布延迟(均值120ms)
# - 标点符号前停顿
# - 每隔几个字思考停顿
# - 2%概率模拟打错字
# - 3%概率长时间分心
```

#### BrowserFingerprint - 浏览器指纹优化
```python
from anti_detection import BrowserFingerprint

# 隐藏WebDriver特征
BrowserFingerprint.stealth_mode(page)

# 注入人类行为监听器
BrowserFingerprint.inject_human_behavior_listeners(page)
```

### 2. **隐身浏览器** (`stealth_browser.py`)

```python
from stealth_browser import init_stealth_browser

# 初始化隐身浏览器
page = init_stealth_browser(
    headless=False,              # 是否无头模式
    proxy="http://ip:port",      # 代理(可选)
    user_agent="custom UA"       # 自定义UA(可选)
)

# 自动配置:
# ✓ 隐藏 navigator.webdriver
# ✓ 伪造 plugins 和 mimeTypes
# ✓ 覆盖 permissions API
# ✓ 删除自动化标识
# ✓ Canvas/WebGL/音频指纹防护
# ✓ 随机窗口大小
# ✓ 真实语言设置
```

### 3. **增强填写函数** (`wenjuan_enhanced.py`)

所有原有的问卷填写函数都已增强,自动集成反检测功能:

```python
from wenjuan_enhanced import *

# 填空题 - 单行
wenjuan1(page, q_num=1, text=["答案1", "答案2", "答案3"])

# 填空题 - 多行
wenjuan2(page, question_number=2, text=["长答案..."])

# 单选题
wenjuan3(page, question_number=3, option_num=4, weight=[1,2,3,4])

# 单选题 - 带填空
wenjuan3A(page, question_number=4, option_num=5, text=["补充内容"], weight=[1,1,3,1,1])

# 多选题
wenjuan4(page, question_number=5, option_num=5, weight=[1,1,1,1,1], choice_num=2)

# 多选题 - 带填空
wenjuan4A(page, question_number=6, option_num=4, text=["其他"], weight=[1,1,1,1], choice_num=2)

# 量表题
wenjuan5(page, q_num=7, option_num=5, weight=[1,2,3,2,1])

# 矩阵题
wenjuan6(page, question_number=8, number=1, option_num=5, weight=[1,2,3,2,1])

# 下拉选择
wenjuan7(page, question_number=9, option_num=5, weight=[1,1,1,1,1])

# 简答题
wenjuan8(page, question_number=10, text="详细的回答内容...")

# 点击下一页
fany(page)

# 勾选协议
wenjuan1phone(page)
```

---

## 快速开始

### 安装依赖

```bash
pip install DrissionPage
```

### 基本使用

```python
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection
from wenjuan_enhanced import *

# 1. 初始化浏览器
page = init_stealth_browser(headless=False)

# 2. 访问问卷
page.get("https://www.wjx.cn/vm/XXXXXXX.aspx")

# 3. 启用反检测
init_anti_detection(page)

# 4. 填写问卷
wenjuan1phone(page)  # 勾选协议
wenjuan1(page, 1, ["张三", "李四"])  # 填空题
wenjuan3(page, 2, 4, [1,2,3,4])      # 单选题
fany(page)  # 下一页

# 5. 提交
submit_btn = page.ele('#ctlNext')
from anti_detection import smart_click
smart_click(page, submit_btn)

# 6. 关闭
page.quit()
```

---

## 详细使用指南

### 场景1: 替换现有项目的 wenjuan.py

如果你已经有基于 DrissionPage 的项目,只需要:

1. **复制三个文件到你的项目目录:**
   - `anti_detection.py`
   - `stealth_browser.py`
   - `wenjuan_enhanced.py`

2. **修改浏览器初始化代码:**

   **原代码:**
   ```python
   from DrissionPage import ChromiumPage
   page = ChromiumPage()
   ```

   **新代码:**
   ```python
   from stealth_browser import init_stealth_browser
   page = init_stealth_browser(headless=False)
   ```

3. **修改导入语句:**

   **原代码:**
   ```python
   from Client.TOOLS.wenjuan import wenjuan1, wenjuan2, ...
   ```

   **新代码:**
   ```python
   from wenjuan_enhanced import wenjuan1, wenjuan2, ...
   ```

4. **添加初始化代码(访问问卷后):**
   ```python
   from anti_detection import init_anti_detection
   page.get(url)
   init_anti_detection(page)  # 添加这一行
   ```

就这么简单!所有函数接口保持不变。

### 场景2: 集成到现有的 main_wjx.py

在你的 `main_wjx.py` 中:

```python
import datetime
import os
import random
import time
import requests

# ========== 修改导入 ==========
# 原: from Client.TOOLS.Tools import initDrissionPage
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection

# 原: from Client.TOOLS.wenjuan import (...)
from wenjuan_enhanced import (
    wenjuan1, wenjuan2, wenjuan3, wenjuan3A, wenjuan4, wenjuan4A,
    wenjuan5, wenjuan6, wenjuan7, wenjuan8, fany, wenjuan1phone
)

def main_wjx(path, url, ti_me, fenshus, api_url, headless_driver, wxup):
    # ... 原有代码 ...
    
    # ========== 修改浏览器初始化 ==========
    # 原: page = initDrissionPage(headless_driver, api_url, wxup)
    page = init_stealth_browser(
        headless=headless_driver,
        proxy=api_url if api_url and str(api_url).strip() else None
    )
    
    # 访问问卷
    page.get(url)
    
    # ========== 添加反检测初始化 ==========
    init_anti_detection(page)
    
    # ... 原有的填写逻辑完全不变 ...
    # wenjuan1(page, ...)
    # wenjuan3(page, ...)
    # ...
```

### 场景3: 批量填写

```python
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection, smart_click
from wenjuan_enhanced import *
import time
import random

def fill_once(url, answers_config):
    """填写一次问卷"""
    page = init_stealth_browser(headless=True)  # 无头模式
    
    try:
        page.get(url)
        time.sleep(random.uniform(2, 4))
        init_anti_detection(page)
        
        # 根据配置填写
        wenjuan1phone(page)
        
        for q in answers_config:
            if q['type'] == 'text':
                wenjuan1(page, q['num'], q['answers'])
            elif q['type'] == 'radio':
                wenjuan3(page, q['num'], q['option_num'], q['weight'])
            elif q['type'] == 'checkbox':
                wenjuan4(page, q['num'], q['option_num'], q['weight'], q['choice_num'])
            # ... 其他题型
        
        # 提交
        submit_btn = page.ele('#ctlNext', timeout=5)
        if submit_btn:
            smart_click(page, submit_btn)
            time.sleep(3)
            return True
        return False
    
    except Exception as e:
        print(f"填写失败: {e}")
        return False
    finally:
        page.quit()

# 批量填写
answers_config = [
    {'type': 'text', 'num': 1, 'answers': ['张三', '李四', '王五']},
    {'type': 'radio', 'num': 2, 'option_num': 4, 'weight': [1,2,3,4]},
    {'type': 'checkbox', 'num': 3, 'option_num': 5, 'weight': [1,1,1,1,1], 'choice_num': 2},
]

url = "https://www.wjx.cn/vm/XXXXXXX.aspx"

for i in range(10):
    print(f"第 {i+1} 次填写...")
    success = fill_once(url, answers_config)
    print(f"结果: {'成功' if success else '失败'}")
    
    if i < 9:
        time.sleep(random.uniform(15, 30))  # 间隔
```

---

## 高级配置

### 自定义贝塞尔曲线参数

```python
from anti_detection import BezierCurve

# 更平滑的曲线(更多控制点)
trajectory = BezierCurve.generate_curve(
    (x1, y1), (x2, y2),
    control_points=3,  # 增加控制点
    steps=80           # 增加步数,更平滑
)

# 更快速的移动(减少步数)
trajectory = BezierCurve.generate_curve(
    (x1, y1), (x2, y2),
    control_points=2,
    steps=20  # 减少步数
)
```

### 自定义打字速度

修改 `anti_detection.py` 中的 `TypingSimulator.human_typing`:

```python
# 快速打字者
base_delay = random.gauss(0.08, 0.03)  # 均值80ms

# 慢速打字者
base_delay = random.gauss(0.18, 0.06)  # 均值180ms

# 中等速度(默认)
base_delay = random.gauss(0.12, 0.04)  # 均值120ms
```

### 自定义犹豫概率

```python
from anti_detection import HumanBehavior

# 更频繁的犹豫(像新手)
HumanBehavior.hesitation_behavior(page, probability=0.3)

# 较少犹豫(像熟练用户)
HumanBehavior.hesitation_behavior(page, probability=0.05)
```

### 代理IP配置

```python
# HTTP代理
page = init_stealth_browser(proxy="http://127.0.0.1:7890")

# HTTPS代理
page = init_stealth_browser(proxy="https://127.0.0.1:7890")

# 用户名密码代理
page = init_stealth_browser(proxy="http://user:pass@ip:port")

# 代理列表轮换
proxy_list = [
    "http://proxy1:port",
    "http://proxy2:port",
    "http://proxy3:port"
]
import random
page = init_stealth_browser(proxy=random.choice(proxy_list))
```

---

## 常见问题

### Q1: 为什么还是被检测为机器?

**可能原因:**
1. **IP被封禁** - 使用高质量代理IP
2. **提交频率过高** - 增加间隔时间(建议15-30秒)
3. **答案过于相似** - 增加答案随机性
4. **浏览器指纹** - 确保调用了 `init_anti_detection(page)`
5. **问卷特殊检测** - 某些问卷有额外的JavaScript检测

**解决方案:**
```python
# 1. 启用代理
page = init_stealth_browser(proxy="http://ip:port")

# 2. 增加间隔
time.sleep(random.uniform(20, 40))

# 3. 随机化答案
answers = ["答案1", "答案2", "答案3", "答案4", "答案5"]
random.shuffle(answers)

# 4. 确保初始化
init_anti_detection(page)

# 5. 添加更多人类行为
from anti_detection import HumanBehavior
HumanBehavior.hesitation_behavior(page, probability=0.25)
```

### Q2: 如何验证反检测是否生效?

访问这些检测网站:

```python
test_sites = [
    "https://bot.sannysoft.com/",           # 机器人检测
    "https://abrahamjuliot.github.io/creepjs/",  # 指纹检测
    "https://pixelscan.net/",               # 综合检测
]

page = init_stealth_browser(headless=False)
for site in test_sites:
    page.get(site)
    webdriver = page.run_js('return navigator.webdriver;')
    print(f"navigator.webdriver: {webdriver}")  # 应该是 undefined
    input("按回车继续...")
```

### Q3: 无头模式下速度慢怎么办?

```python
# 禁用图片加载
from DrissionPage import ChromiumOptions
co = ChromiumOptions()
co.set_argument('--blink-settings=imagesEnabled=false')
page = ChromiumPage(addr_or_opts=co)

# 或使用更快的网络
co.set_argument('--disable-gpu')
co.set_argument('--disable-software-rasterizer')
```

### Q4: 如何调试?

```python
# 1. 开启有头模式,观察行为
page = init_stealth_browser(headless=False)

# 2. 添加日志
import logging
logging.basicConfig(level=logging.DEBUG)

# 3. 截图保存
page.get_screenshot(path='debug.png')

# 4. 保存HTML
html = page.html
with open('debug.html', 'w', encoding='utf-8') as f:
    f.write(html)
```

---

## 最佳实践

### ✅ DO (推荐做法)

1. **使用高质量代理** - 住宅IP > 数据中心IP
2. **合理的提交间隔** - 15-30秒之间
3. **随机化所有参数** - 答案、延迟、选项权重
4. **模拟真实浏览路径** - 先浏览首页,再进入问卷
5. **保持session一致性** - 同一个浏览器实例完成整个问卷
6. **定期更换User-Agent** - 每批次更换一次
7. **监控成功率** - 成功率低于80%需要调整策略

```python
# 好的实践
page = init_stealth_browser(headless=True, proxy=get_random_proxy())
page.get("https://www.wjx.cn")  # 先访问首页
time.sleep(random.uniform(2, 4))
page.get(questionnaire_url)  # 再进入问卷
init_anti_detection(page)
# ... 填写 ...
time.sleep(random.uniform(20, 35))  # 提交间隔
```

### ❌ DON'T (避免做法)

1. **不要使用免费代理** - 质量差、易被检测
2. **不要高频提交** - 间隔<10秒
3. **不要固定答案** - 每次都一样
4. **不要跳过初始化** - 必须调用 `init_anti_detection()`
5. **不要忽略错误** - 记录并分析失败原因
6. **不要暴力重试** - 失败后等待更长时间
7. **不要在同一IP大量提交** - 容易被封

```python
# 不好的实践
for i in range(100):
    page = init_stealth_browser()
    page.get(url)
    # 没有调用 init_anti_detection() ❌
    wenjuan1(page, 1, ["固定答案"])  # 答案固定 ❌
    submit()
    page.quit()
    time.sleep(5)  # 间隔太短 ❌
    # 没有代理,同一IP ❌
```

### 完整的最佳实践示例

```python
from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection, smart_click
from wenjuan_enhanced import *
import time
import random

def fill_questionnaire_best_practice(url, config):
    """最佳实践填写函数"""
    
    # 1. 获取代理
    proxy = get_proxy_from_pool()  # 从代理池获取
    
    # 2. 随机UA
    ua_list = [...]  # UA列表
    ua = random.choice(ua_list)
    
    # 3. 初始化浏览器
    page = init_stealth_browser(
        headless=True,
        proxy=proxy,
        user_agent=ua
    )
    
    try:
        # 4. 模拟真实浏览路径
        page.get("https://www.wjx.cn")
        time.sleep(random.uniform(2, 4))
        
        # 5. 进入问卷
        page.get(url)
        time.sleep(random.uniform(3, 6))
        
        # 6. 初始化反检测
        init_anti_detection(page)
        
        # 7. 开始前的随机延迟
        time.sleep(random.uniform(2, 5))
        
        # 8. 填写(根据config)
        for question in config['questions']:
            # 随机化答案
            if question['type'] == 'text':
                answer = random.choice(question['answers'])
                wenjuan1(page, question['num'], [answer])
            elif question['type'] == 'radio':
                wenjuan3(page, question['num'], 
                        question['option_num'], question['weight'])
            # ... 其他题型
            
            # 题目间随机延迟
            time.sleep(random.uniform(1, 3))
        
        # 9. 提交前最后检查
        time.sleep(random.uniform(3, 7))
        
        # 10. 智能提交
        submit_btn = page.ele('#ctlNext', timeout=5)
        if submit_btn:
            smart_click(page, submit_btn)
            time.sleep(3)
            
            # 11. 验证提交成功
            if "成功" in page.html or "感谢" in page.html:
                print(f"✅ 提交成功")
                return True
            else:
                print(f"⚠️  提交可能失败")
                return False
        else:
            print(f"❌ 未找到提交按钮")
            return False
    
    except Exception as e:
        print(f"❌ 填写失败: {e}")
        # 截图保存错误
        page.get_screenshot(path=f'error_{int(time.time())}.png')
        return False
    
    finally:
        page.quit()
        # 12. 释放代理回池
        release_proxy(proxy)

# 批量填写
config = {...}  # 问卷配置
url = "https://www.wjx.cn/vm/XXXXXXX.aspx"

success_count = 0
fail_count = 0

for i in range(50):
    print(f"\n{'='*60}")
    print(f"第 {i+1}/50 次填写")
    print(f"{'='*60}")
    
    result = fill_questionnaire_best_practice(url, config)
    
    if result:
        success_count += 1
    else:
        fail_count += 1
        # 失败后延长等待时间
        time.sleep(random.uniform(60, 120))
    
    # 13. 监控成功率
    if (i + 1) % 10 == 0:
        success_rate = success_count / (i + 1) * 100
        print(f"\n当前成功率: {success_rate:.1f}%")
        if success_rate < 70:
            print("⚠️  成功率过低,建议调整策略!")
            break
    
    # 14. 合理间隔
    if i < 49:
        interval = random.uniform(20, 40)
        print(f"等待 {interval:.1f} 秒...")
        time.sleep(interval)

print(f"\n最终成功率: {success_count/50*100:.1f}%")
```

---

## 技术原理

### 为什么会被检测?

问卷星AI检测主要检查:

1. **WebDriver特征** - `navigator.webdriver === true`
2. **浏览器指纹** - plugins、mimeTypes、canvas、WebGL
3. **行为特征** - 鼠标轨迹、打字节奏、滚动模式
4. **时间特征** - 提交间隔、答题速度
5. **网络特征** - IP、User-Agent、Cookie
6. **JavaScript环境** - window对象属性异常

### 本系统如何应对?

| 检测维度 | 我们的对策 |
|---------|-----------|
| WebDriver | 删除 `navigator.webdriver`、覆盖 `chrome` 对象 |
| 浏览器指纹 | 伪造 plugins、Canvas/WebGL 噪声、随机化音频指纹 |
| 鼠标轨迹 | 贝塞尔曲线生成自然曲线、速度变化模拟 |
| 打字节奏 | 正态分布延迟、标点停顿、打错字模拟 |
| 行为模式 | 犹豫、回看、阅读停顿、随机滚动 |
| 时间模式 | 正态分布随机延迟、指数分布思考时间 |
| 网络指纹 | 支持代理、随机UA、真实浏览路径 |

---

## 总结

本系统提供了完整的问卷星反检测解决方案,通过多层次的技术手段模拟真实用户行为。

**关键要点:**
- ✅ 使用 `init_stealth_browser()` 初始化浏览器
- ✅ 访问问卷后立即调用 `init_anti_detection(page)`
- ✅ 使用 `wenjuan_enhanced` 模块的增强函数
- ✅ 配置合理的间隔和代理
- ✅ 监控成功率并及时调整

**联系与支持:**
- 如遇到问题,请检查是否按照最佳实践操作
- 建议先用测试检测网站验证反检测功能
- 批量使用前务必小批量测试成功率

祝你使用顺利! 🎉

"""
问卷星反检测工具模块
实现贝塞尔曲线鼠标轨迹、人类行为模拟等功能
"""

import random
import time
import math
from typing import List, Tuple


class BezierCurve:
    """贝塞尔曲线生成器 - 用于生成自然的鼠标移动轨迹"""
    
    @staticmethod
    def calculate_bezier_point(t: float, points: List[Tuple[float, float]]) -> Tuple[float, float]:
        """
        计算贝塞尔曲线上的点
        Args:
            t: 参数(0-1)
            points: 控制点列表
        Returns:
            (x, y) 坐标
        """
        n = len(points) - 1
        x = y = 0
        for i, (px, py) in enumerate(points):
            # 伯恩斯坦多项式
            coefficient = math.comb(n, i) * (1 - t) ** (n - i) * t ** i
            x += coefficient * px
            y += coefficient * py
        return (x, y)
    
    @staticmethod
    def generate_curve(start: Tuple[float, float], end: Tuple[float, float], 
                       control_points: int = 2, steps: int = 50) -> List[Tuple[float, float]]:
        """
        生成贝塞尔曲线轨迹
        Args:
            start: 起点坐标
            end: 终点坐标
            control_points: 控制点数量(1-3)
            steps: 轨迹点数量
        Returns:
            轨迹点列表
        """
        points = [start]
        
        # 生成随机控制点,使轨迹更自然
        for i in range(control_points):
            # 在起点和终点之间生成偏移
            ratio = (i + 1) / (control_points + 1)
            base_x = start[0] + (end[0] - start[0]) * ratio
            base_y = start[1] + (end[1] - start[1]) * ratio
            
            # 添加随机偏移量
            distance = math.sqrt((end[0] - start[0])**2 + (end[1] - start[1])**2)
            offset_range = distance * 0.2  # 偏移范围为总距离的20%
            
            offset_x = random.uniform(-offset_range, offset_range)
            offset_y = random.uniform(-offset_range, offset_range)
            
            points.append((base_x + offset_x, base_y + offset_y))
        
        points.append(end)
        
        # 生成曲线上的点
        trajectory = []
        for i in range(steps):
            t = i / (steps - 1)
            point = BezierCurve.calculate_bezier_point(t, points)
            trajectory.append(point)
        
        return trajectory


class HumanBehavior:
    """人类行为模拟器"""
    
    @staticmethod
    def random_delay(min_ms: int = 300, max_ms: int = 1200, 
                    distribution: str = 'normal') -> None:
        """
        智能随机延迟
        Args:
            min_ms: 最小延迟(毫秒)
            max_ms: 最大延迟(毫秒)
            distribution: 分布类型 ('normal', 'uniform', 'exponential')
        """
        if distribution == 'normal':
            # 正态分布,更符合人类反应时间
            mean = (min_ms + max_ms) / 2
            std = (max_ms - min_ms) / 6  # 99.7%的值在范围内
            delay = random.gauss(mean, std)
            delay = max(min_ms, min(max_ms, delay))
        elif distribution == 'exponential':
            # 指数分布,模拟思考时间
            scale = (max_ms - min_ms) / 3
            delay = min_ms + random.expovariate(1/scale) if scale > 0 else min_ms
            delay = min(max_ms, delay)
        else:
            # 均匀分布
            delay = random.uniform(min_ms, max_ms)
        
        time.sleep(delay / 1000)
    
    @staticmethod
    def reading_pause(text_length: int) -> None:
        """
        根据文本长度模拟阅读停顿
        Args:
            text_length: 文本字符数
        """
        # 人类阅读速度约为每分钟200-300字
        reading_speed = random.uniform(200, 300) / 60  # 每秒字数
        base_time = text_length / reading_speed
        
        # 添加随机波动
        actual_time = base_time * random.uniform(0.7, 1.3)
        
        # 最少停顿0.5秒,最多10秒
        actual_time = max(0.5, min(10, actual_time))
        
        time.sleep(actual_time)
    
    @staticmethod
    def hesitation_behavior(page, probability: float = 0.15) -> None:
        """
        模拟犹豫行为 - 随机触发
        Args:
            page: DrissionPage 页面对象
            probability: 触发概率
        """
        if random.random() < probability:
            behavior = random.choice([
                'scroll_back',      # 回看
                'mouse_wander',     # 鼠标游走
                'pause_thinking',   # 停顿思考
            ])
            
            if behavior == 'scroll_back':
                # 向上滚动一点再滚回来
                scroll_amount = random.randint(50, 150)
                page.run_js(f"window.scrollBy(0, -{scroll_amount});")
                time.sleep(random.uniform(0.5, 1.5))
                page.run_js(f"window.scrollBy(0, {scroll_amount});")
                time.sleep(random.uniform(0.3, 0.8))
            
            elif behavior == 'mouse_wander':
                # 鼠标随机移动
                for _ in range(random.randint(2, 4)):
                    x = random.randint(100, 800)
                    y = random.randint(100, 600)
                    js = f"""
                    var event = new MouseEvent('mousemove', {{
                        'clientX': {x},
                        'clientY': {y},
                        'bubbles': true
                    }});
                    document.dispatchEvent(event);
                    """
                    page.run_js(js)
                    time.sleep(random.uniform(0.1, 0.3))
            
            elif behavior == 'pause_thinking':
                # 单纯停顿
                time.sleep(random.uniform(1.0, 3.0))
    
    @staticmethod
    def natural_scroll(page, target_element=None) -> None:
        """
        自然的滚动行为
        Args:
            page: DrissionPage 页面对象
            target_element: 目标元素(如果有)
        """
        if target_element:
            # 先滚动到元素附近而不是精确位置
            try:
                page.run_js("""
                    arguments[0].scrollIntoView({
                        behavior: 'smooth',
                        block: 'center',
                        inline: 'nearest'
                    });
                """, target_element)
            except:
                pass
        
        # 随机多次小幅度滚动,模拟调整视角
        for _ in range(random.randint(1, 3)):
            scroll_amount = random.randint(-50, 100)
            page.run_js(f"window.scrollBy(0, {scroll_amount});")
            time.sleep(random.uniform(0.1, 0.4))


class MouseSimulator:
    """鼠标模拟器 - 使用贝塞尔曲线"""
    
    @staticmethod
    def move_to_element(page, element) -> None:
        """
        使用贝塞尔曲线移动鼠标到元素
        Args:
            page: DrissionPage 页面对象
            element: 目标元素
        """
        try:
            # 获取当前鼠标位置(假设在随机位置)
            current_x = random.randint(100, 500)
            current_y = random.randint(100, 400)
            
            # 获取目标元素位置
            rect = page.run_js("""
                var rect = arguments[0].getBoundingClientRect();
                return {
                    x: rect.left + rect.width / 2,
                    y: rect.top + rect.height / 2,
                    width: rect.width,
                    height: rect.height
                };
            """, element)
            
            if not rect:
                return
            
            # 目标位置添加随机偏移(不是精确点击中心)
            target_x = rect['x'] + random.uniform(-rect['width']*0.2, rect['width']*0.2)
            target_y = rect['y'] + random.uniform(-rect['height']*0.2, rect['height']*0.2)
            
            # 生成贝塞尔曲线轨迹
            trajectory = BezierCurve.generate_curve(
                (current_x, current_y),
                (target_x, target_y),
                control_points=random.randint(2, 3),
                steps=random.randint(30, 50)
            )
            
            # 沿轨迹移动鼠标
            for i, (x, y) in enumerate(trajectory):
                js = f"""
                var event = new MouseEvent('mousemove', {{
                    'clientX': {x},
                    'clientY': {y},
                    'bubbles': true,
                    'cancelable': true
                }});
                document.dispatchEvent(event);
                """
                page.run_js(js)
                
                # 速度变化:开始快,中间慢,结束时减速
                progress = i / len(trajectory)
                if progress < 0.3:
                    delay = random.uniform(0.003, 0.008)  # 快速移动
                elif progress < 0.7:
                    delay = random.uniform(0.008, 0.015)  # 减速
                else:
                    delay = random.uniform(0.015, 0.025)  # 接近目标时很慢
                
                time.sleep(delay)
            
            # 到达后短暂停顿
            time.sleep(random.uniform(0.05, 0.15))
            
        except Exception as e:
            print(f"鼠标移动失败: {e}")
    
    @staticmethod
    def human_click(page, element) -> None:
        """
        模拟人类点击行为
        Args:
            page: DrissionPage 页面对象
            element: 要点击的元素
        """
        try:
            # 先移动鼠标到元素
            MouseSimulator.move_to_element(page, element)
            
            # 触发鼠标事件序列: mouseover -> mouseenter -> mousedown -> mouseup -> click
            page.run_js("""
                var element = arguments[0];
                
                // mouseover
                var overEvent = new MouseEvent('mouseover', {bubbles: true, cancelable: true});
                element.dispatchEvent(overEvent);
                
                setTimeout(function() {
                    // mouseenter
                    var enterEvent = new MouseEvent('mouseenter', {bubbles: true, cancelable: true});
                    element.dispatchEvent(enterEvent);
                }, 10);
                
                setTimeout(function() {
                    // mousedown
                    var downEvent = new MouseEvent('mousedown', {bubbles: true, cancelable: true});
                    element.dispatchEvent(downEvent);
                }, 20);
                
                setTimeout(function() {
                    // mouseup
                    var upEvent = new MouseEvent('mouseup', {bubbles: true, cancelable: true});
                    element.dispatchEvent(upEvent);
                }, """ + str(random.randint(50, 150)) + """);
                
                setTimeout(function() {
                    // click
                    var clickEvent = new MouseEvent('click', {bubbles: true, cancelable: true});
                    element.dispatchEvent(clickEvent);
                }, """ + str(random.randint(60, 180)) + """);
            """, element)
            
            # 等待事件完成
            time.sleep(random.uniform(0.15, 0.3))
            
        except Exception as e:
            print(f"人类点击失败: {e}")
            # 降级到普通点击
            try:
                element.click()
            except:
                pass


class TypingSimulator:
    """打字模拟器 - 模拟真实打字节奏"""
    
    @staticmethod
    def human_typing(element, text: str, page=None) -> None:
        """
        模拟人类打字
        Args:
            element: 输入元素
            text: 要输入的文本
            page: DrissionPage 页面对象(可选)
        """
        try:
            # 先清空
            try:
                element.clear()
            except:
                pass
            
            # 先点击聚焦
            if page:
                MouseSimulator.human_click(page, element)
            else:
                element.click()
            
            time.sleep(random.uniform(0.1, 0.3))
            
            # 逐字输入
            for i, char in enumerate(text):
                # 输入字符
                element.input(char, clear=False)
                
                # 计算延迟
                base_delay = random.gauss(0.12, 0.04)  # 正态分布,均值120ms
                base_delay = max(0.05, min(0.25, base_delay))
                
                # 特殊情况调整
                # 1. 开始打字时稍慢
                if i == 0:
                    base_delay += random.uniform(0.1, 0.3)
                
                # 2. 标点符号前停顿
                if i > 0 and text[i-1] in ',.!?;:。,!?;:':
                    base_delay += random.uniform(0.2, 0.5)
                
                # 3. 空格前停顿(思考下一个词)
                if char == ' ':
                    base_delay += random.uniform(0.1, 0.3)
                
                # 4. 每隔几个字停顿一下(思考)
                if i > 0 and i % random.randint(5, 10) == 0:
                    base_delay += random.uniform(0.3, 0.8)
                
                # 5. 偶尔打字快一点或慢一点(情绪波动)
                if random.random() < 0.1:
                    base_delay *= random.uniform(0.5, 1.8)
                
                # 6. 极低概率的长时间停顿(被打断/分心)
                if random.random() < 0.03:
                    base_delay += random.uniform(1.0, 3.0)
                
                time.sleep(base_delay)
                
                # 7. 极低概率模拟打错字后删除重打
                if random.random() < 0.02 and i < len(text) - 1:
                    time.sleep(random.uniform(0.1, 0.3))
                    # 模拟退格(实际上不删,只是延迟模拟)
                    time.sleep(random.uniform(0.15, 0.25))
            
            # 输入完成后短暂停顿
            time.sleep(random.uniform(0.2, 0.5))
            
        except Exception as e:
            print(f"打字模拟失败: {e}")
            # 降级到普通输入
            try:
                element.input(text)
            except:
                pass


class BrowserFingerprint:
    """浏览器指纹优化 - 隐藏自动化特征"""
    
    @staticmethod
    def stealth_mode(page) -> None:
        """
        启用隐身模式 - 隐藏 WebDriver 特征
        Args:
            page: DrissionPage 页面对象
        """
        try:
            # 执行反检测脚本
            js_code = """
            // 1. 覆盖 navigator.webdriver
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
            
            // 2. 覆盖 plugins 和 mimeTypes
            Object.defineProperty(navigator, 'plugins', {
                get: () => [
                    {name: 'Chrome PDF Plugin', filename: 'internal-pdf-viewer', description: 'Portable Document Format'},
                    {name: 'Chrome PDF Viewer', filename: 'mhjfbmdgcfjbbpaeojofohoefgiehjai', description: ''},
                    {name: 'Native Client', filename: 'internal-nacl-plugin', description: ''}
                ]
            });
            
            // 3. 覆盖 permissions
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({state: Notification.permission}) :
                    originalQuery(parameters)
            );
            
            // 4. 移除自动化标识
            delete window.cdc_adoQpoasnfa76pfcZLmcfl_Array;
            delete window.cdc_adoQpoasnfa76pfcZLmcfl_Promise;
            delete window.cdc_adoQpoasnfa76pfcZLmcfl_Symbol;
            
            // 5. 覆盖 chrome 对象
            if (!window.chrome) {
                window.chrome = {
                    runtime: {}
                };
            }
            
            // 6. 覆盖语言属性
            Object.defineProperty(navigator, 'languages', {
                get: () => ['zh-CN', 'zh', 'en-US', 'en']
            });
            
            // 7. 覆盖 platform
            Object.defineProperty(navigator, 'platform', {
                get: () => 'Win32'
            });
            
            // 8. 添加真实的屏幕属性
            Object.defineProperty(screen, 'availWidth', {
                get: () => window.screen.width
            });
            Object.defineProperty(screen, 'availHeight', {
                get: () => window.screen.height - 40
            });
            
            // 9. 修改 navigator.maxTouchPoints
            Object.defineProperty(navigator, 'maxTouchPoints', {
                get: () => 0
            });
            
            // 10. 添加真实的电池 API
            if (!navigator.getBattery) {
                navigator.getBattery = () => Promise.resolve({
                    charging: true,
                    chargingTime: 0,
                    dischargingTime: Infinity,
                    level: 1
                });
            }
            """
            
            page.run_js(js_code)
            
        except Exception as e:
            print(f"隐身模式启用失败: {e}")
    
    @staticmethod
    def inject_human_behavior_listeners(page) -> None:
        """
        注入人类行为监听器
        Args:
            page: DrissionPage 页面对象
        """
        try:
            js_code = """
            // 创建随机鼠标移动
            (function() {
                var lastMove = Date.now();
                var moveCount = 0;
                
                // 监听真实的鼠标移动
                document.addEventListener('mousemove', function(e) {
                    lastMove = Date.now();
                    moveCount++;
                });
                
                // 定期生成微小的随机移动
                setInterval(function() {
                    if (Date.now() - lastMove > 5000 && Math.random() < 0.3) {
                        var event = new MouseEvent('mousemove', {
                            clientX: Math.random() * window.innerWidth,
                            clientY: Math.random() * window.innerHeight,
                            bubbles: true
                        });
                        document.dispatchEvent(event);
                    }
                }, 3000);
            })();
            
            // 模拟键盘活动
            (function() {
                var keys = ['Shift', 'Control', 'Alt'];
                setInterval(function() {
                    if (Math.random() < 0.05) {
                        var event = new KeyboardEvent('keydown', {
                            key: keys[Math.floor(Math.random() * keys.length)],
                            bubbles: true
                        });
                        document.dispatchEvent(event);
                    }
                }, 10000);
            })();
            """
            
            page.run_js(js_code)
            
        except Exception as e:
            print(f"行为监听器注入失败: {e}")


# 便捷函数导出
def init_anti_detection(page) -> None:
    """
    初始化反检测机制
    Args:
        page: DrissionPage 页面对象
    """
    BrowserFingerprint.stealth_mode(page)
    BrowserFingerprint.inject_human_behavior_listeners(page)
    HumanBehavior.random_delay(500, 1500)


def smart_click(page, element) -> None:
    """
    智能点击 - 使用贝塞尔曲线和随机延迟
    """
    HumanBehavior.random_delay(200, 600)
    HumanBehavior.hesitation_behavior(page, probability=0.1)
    MouseSimulator.human_click(page, element)


def smart_input(page, element, text: str) -> None:
    """
    智能输入 - 模拟真实打字
    """
    HumanBehavior.random_delay(300, 800)
    HumanBehavior.reading_pause(len(text))
    TypingSimulator.human_typing(element, text, page)


def smart_scroll(page, element=None) -> None:
    """
    智能滚动 - 自然滚动行为
    """
    HumanBehavior.random_delay(200, 500)
    HumanBehavior.natural_scroll(page, element)

"""
DrissionPage 增强初始化模块
添加完整的反检测配置
"""

from DrissionPage import ChromiumOptions, ChromiumPage
import random


def init_stealth_browser(headless=False, proxy=None, user_agent=None):
    """
    初始化隐身浏览器
    Args:
        headless: 是否无头模式
        proxy: 代理服务器地址 (格式: "http://ip:port" 或 "ip:port")
        user_agent: 自定义 User-Agent
    Returns:
        page: ChromiumPage 实例
    """
    # 创建配置对象
    co = ChromiumOptions()
    
    # ========== 基础配置 ==========
    # 无头模式
    if headless:
        co.headless(True)
    
    # 代理配置
    if proxy and str(proxy).strip() and proxy != "--无":
        proxy_str = str(proxy).strip()
        # 处理代理格式
        if not proxy_str.startswith('http://') and not proxy_str.startswith('https://'):
            proxy_str = f'http://{proxy_str}'
        co.set_proxy(proxy_str)
    
    # User-Agent
    if user_agent:
        co.set_user_agent(user_agent)
    else:
        # 使用真实的 Windows Chrome User-Agent
        ua_list = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
        ]
        co.set_user_agent(random.choice(ua_list))
    
    # ========== 反检测配置 ==========
    
    # 1. 禁用自动化标识
    co.set_argument('--disable-blink-features=AutomationControlled')
    
    # 2. 排除启用自动化开关
    co.set_argument('--enable-automation', False)
    
    # 3. 禁用保存密码提示
    co.set_pref('credentials_enable_service', False)
    co.set_pref('profile.password_manager_enabled', False)
    
    # 4. 禁用图片(可选,加快加载速度)
    # co.set_argument('--blink-settings=imagesEnabled=false')
    
    # 5. 其他反检测参数
    co.set_argument('--disable-gpu')  # 禁用GPU加速
    co.set_argument('--no-sandbox')  # 禁用沙箱模式
    co.set_argument('--disable-dev-shm-usage')  # 解决资源限制
    co.set_argument('--disable-extensions')  # 禁用扩展
    co.set_argument('--disable-plugins-discovery')  # 禁用插件发现
    co.set_argument('--start-maximized')  # 最大化窗口
    
    # 6. 语言设置
    co.set_argument('--lang=zh-CN')
    
    # 7. 窗口大小(模拟真实用户屏幕)
    window_sizes = [
        (1920, 1080),
        (1366, 768),
        (1536, 864),
        (1440, 900),
    ]
    width, height = random.choice(window_sizes)
    co.set_argument(f'--window-size={width},{height}')
    
    # 8. 设置首选项 - 隐藏 WebDriver
    co.set_pref('excludeSwitches', ['enable-automation'])
    co.set_pref('useAutomationExtension', False)
    
    # 9. 实验性选项
    co.set_argument('--disable-features=IsolateOrigins,site-per-process')
    
    # 10. 禁用通知
    co.set_pref('profile.default_content_setting_values.notifications', 2)
    
    # 11. 禁用地理位置
    co.set_pref('profile.default_content_setting_values.geolocation', 2)
    
    # 12. 时区设置(可选)
    # co.set_argument('--timezone=Asia/Shanghai')
    
    # ========== 创建页面 ==========
    try:
        page = ChromiumPage(addr_or_opts=co)
        
        # ========== 注入反检测脚本 ==========
        inject_stealth_js(page)
        
        print("✅ 隐身浏览器初始化成功")
        return page
    
    except Exception as e:
        print(f"❌ 浏览器初始化失败: {e}")
        raise


def inject_stealth_js(page):
    """
    注入反检测 JavaScript
    Args:
        page: ChromiumPage 实例
    """
    # 完整的反检测脚本
    stealth_js = """
    // ========== WebDriver 检测规避 ==========
    
    // 1. 覆盖 navigator.webdriver
    Object.defineProperty(navigator, 'webdriver', {
        get: () => undefined,
        configurable: true
    });
    
    // 2. 删除 window.navigator.webdriver
    delete navigator.__proto__.webdriver;
    
    // 3. 覆盖 chrome 对象
    window.chrome = {
        runtime: {},
        loadTimes: function() {},
        csi: function() {},
        app: {}
    };
    
    // 4. 覆盖 permissions
    const originalQuery = window.navigator.permissions.query;
    window.navigator.permissions.query = (parameters) => (
        parameters.name === 'notifications' ?
            Promise.resolve({ state: Notification.permission }) :
            originalQuery(parameters)
    );
    
    // 5. 覆盖 plugins
    Object.defineProperty(navigator, 'plugins', {
        get: () => [
            {
                0: {type: "application/x-google-chrome-pdf", suffixes: "pdf", description: "Portable Document Format"},
                description: "Portable Document Format",
                filename: "internal-pdf-viewer",
                length: 1,
                name: "Chrome PDF Plugin"
            },
            {
                0: {type: "application/pdf", suffixes: "pdf", description: ""},
                description: "",
                filename: "mhjfbmdgcfjbbpaeojofohoefgiehjai",
                length: 1,
                name: "Chrome PDF Viewer"
            },
            {
                0: {type: "application/x-nacl", suffixes: "", description: "Native Client Executable"},
                1: {type: "application/x-pnacl", suffixes: "", description: "Portable Native Client Executable"},
                description: "",
                filename: "internal-nacl-plugin",
                length: 2,
                name: "Native Client"
            }
        ],
        configurable: true
    });
    
    // 6. 覆盖 mimeTypes
    Object.defineProperty(navigator, 'mimeTypes', {
        get: () => [
            {type: "application/pdf", suffixes: "pdf", description: "Portable Document Format"},
            {type: "application/x-google-chrome-pdf", suffixes: "pdf", description: "Portable Document Format"},
            {type: "application/x-nacl", suffixes: "", description: "Native Client Executable"},
            {type: "application/x-pnacl", suffixes: "", description: "Portable Native Client Executable"}
        ],
        configurable: true
    });
    
    // 7. 覆盖语言
    Object.defineProperty(navigator, 'languages', {
        get: () => ['zh-CN', 'zh', 'en-US', 'en'],
        configurable: true
    });
    
    // 8. 平台信息
    Object.defineProperty(navigator, 'platform', {
        get: () => 'Win32',
        configurable: true
    });
    
    // 9. 硬件并发数
    Object.defineProperty(navigator, 'hardwareConcurrency', {
        get: () => 8,
        configurable: true
    });
    
    // 10. 设备内存
    Object.defineProperty(navigator, 'deviceMemory', {
        get: () => 8,
        configurable: true
    });
    
    // 11. 覆盖 maxTouchPoints
    Object.defineProperty(navigator, 'maxTouchPoints', {
        get: () => 0,
        configurable: true
    });
    
    // 12. 屏幕信息
    Object.defineProperty(screen, 'availWidth', {
        get: () => window.screen.width,
        configurable: true
    });
    Object.defineProperty(screen, 'availHeight', {
        get: () => window.screen.height - 40,
        configurable: true
    });
    
    // 13. 电池 API
    if (!navigator.getBattery) {
        navigator.getBattery = () => Promise.resolve({
            charging: true,
            chargingTime: 0,
            dischargingTime: Infinity,
            level: 1,
            addEventListener: () => {},
            removeEventListener: () => {},
            dispatchEvent: () => true
        });
    }
    
    // 14. 连接信息
    Object.defineProperty(navigator, 'connection', {
        get: () => ({
            effectiveType: '4g',
            rtt: 50,
            downlink: 10,
            saveData: false
        }),
        configurable: true
    });
    
    // 15. 删除自动化相关属性
    delete window.cdc_adoQpoasnfa76pfcZLmcfl_Array;
    delete window.cdc_adoQpoasnfa76pfcZLmcfl_Promise;
    delete window.cdc_adoQpoasnfa76pfcZLmcfl_Symbol;
    delete window.cdc_adoQpoasnfa76pfcZLmcfl_Object;
    delete window.cdc_adoQpoasnfa76pfcZLmcfl_Proxy;
    
    // 16. 覆盖 toString
    const originalToString = Function.prototype.toString;
    Function.prototype.toString = function() {
        if (this === navigator.permissions.query) {
            return 'function query() { [native code] }';
        }
        return originalToString.call(this);
    };
    
    // 17. 时间精度随机化(防止时间戳检测)
    const originalDate = Date;
    Date = class extends originalDate {
        constructor() {
            super();
            // 添加微小的随机偏移(0-5ms)
            const offset = Math.random() * 5;
            this.setTime(this.getTime() + offset);
        }
    };
    Date.now = function() {
        return originalDate.now() + Math.random() * 5;
    };
    
    // ========== Canvas 指纹防护 ==========
    const originalGetContext = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function(type, attributes) {
        const context = originalGetContext.call(this, type, attributes);
        if (type === '2d') {
            const originalFillText = context.fillText;
            context.fillText = function() {
                // 添加微小的随机噪声
                arguments[1] += Math.random() * 0.0001;
                arguments[2] += Math.random() * 0.0001;
                return originalFillText.apply(this, arguments);
            };
        }
        return context;
    };
    
    // ========== WebGL 指纹防护 ==========
    const getParameter = WebGLRenderingContext.prototype.getParameter;
    WebGLRenderingContext.prototype.getParameter = function(parameter) {
        // 随机化 WebGL 参数
        if (parameter === 37445) {
            return 'Intel Inc.';
        }
        if (parameter === 37446) {
            return 'Intel(R) HD Graphics';
        }
        return getParameter.call(this, parameter);
    };
    
    // ========== 音频指纹防护 ==========
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (AudioContext) {
        const originalCreateOscillator = AudioContext.prototype.createOscillator;
        AudioContext.prototype.createOscillator = function() {
            const oscillator = originalCreateOscillator.call(this);
            const originalStart = oscillator.start;
            oscillator.start = function() {
                // 添加微小的频率随机化
                oscillator.frequency.value += Math.random() * 0.001;
                return originalStart.apply(this, arguments);
            };
            return oscillator;
        };
    }
    
    // ========== 鼠标和键盘事件监听 ==========
    let lastMouseMove = Date.now();
    let mouseMoveCount = 0;
    
    document.addEventListener('mousemove', function() {
        lastMouseMove = Date.now();
        mouseMoveCount++;
    }, true);
    
    // 定期生成随机鼠标移动
    setInterval(function() {
        if (Date.now() - lastMouseMove > 8000 && Math.random() < 0.2) {
            const event = new MouseEvent('mousemove', {
                clientX: Math.random() * window.innerWidth,
                clientY: Math.random() * window.innerHeight,
                bubbles: true
            });
            document.dispatchEvent(event);
        }
    }, 5000);
    
    // ========== 滚动事件模拟 ==========
    let lastScroll = Date.now();
    window.addEventListener('scroll', function() {
        lastScroll = Date.now();
    }, true);
    
    // 定期生成微小的随机滚动
    setInterval(function() {
        if (Date.now() - lastScroll > 15000 && Math.random() < 0.1) {
            window.scrollBy(0, Math.random() * 10 - 5);
        }
    }, 10000);
    
    console.log('🛡️ 反检测脚本已注入');
    """
    
    try:
        # 注入脚本
        page.run_js(stealth_js)
        print("✅ 反检测脚本注入成功")
    except Exception as e:
        print(f"⚠️ 反检测脚本注入失败: {e}")


def enhance_existing_page(page):
    """
    为已有的页面增强反检测功能
    Args:
        page: 现有的 ChromiumPage 实例
    """
    inject_stealth_js(page)
    print("✅ 已有页面已增强")


# 使用示例
if __name__ == '__main__':
    # 创建隐身浏览器
    page = init_stealth_browser(headless=False)
    
    # 测试访问问卷星
    page.get('https://www.wjx.cn')
    
    import time
    time.sleep(5)
    
    # 检查 webdriver 属性
    result = page.run_js('return navigator.webdriver;')
    print(f"navigator.webdriver: {result}")  # 应该是 undefined
    
    page.quit()

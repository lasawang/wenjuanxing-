"""
问卷星反检测系统 - 完整测试示例
演示如何使用增强的填写功能
"""

from stealth_browser import init_stealth_browser
from anti_detection import init_anti_detection, smart_click, smart_input
from wenjuan_enhanced import (
    wenjuan1, wenjuan2, wenjuan3, wenjuan4,
    wenjuan5, wenjuan6, wenjuan7, wenjuan8,
    fany, wenjuan1phone
)
import time
import random


def test_questionnaire_filling():
    """
    测试问卷填写流程
    """
    print("=" * 60)
    print("问卷星反检测系统测试")
    print("=" * 60)
    
    # ========== 1. 初始化隐身浏览器 ==========
    print("\n[1/5] 初始化隐身浏览器...")
    page = init_stealth_browser(
        headless=False,  # 设置为 False 可以看到浏览器操作
        proxy=None,      # 如需代理: "http://ip:port"
        user_agent=None  # 使用默认随机 UA
    )
    
    # ========== 2. 访问问卷星测试页面 ==========
    print("\n[2/5] 访问问卷星...")
    # 替换为你的问卷链接
    questionnaire_url = "https://www.wjx.cn/vm/XXXXXXX.aspx"
    
    page.get(questionnaire_url)
    time.sleep(random.uniform(2, 4))  # 等待页面加载
    
    # ========== 3. 初始化反检测机制 ==========
    print("\n[3/5] 启用反检测机制...")
    init_anti_detection(page)
    
    # ========== 4. 填写问卷 ==========
    print("\n[4/5] 开始填写问卷...")
    
    try:
        # 示例: 勾选协议
        print("  ✓ 勾选协议...")
        wenjuan1phone(page)
        
        # 示例: 填写第1题 - 填空题
        print("  ✓ 填写第1题(填空题)...")
        wenjuan1(page, q_num=1, text=["张三", "李四", "王五"])
        
        # 示例: 填写第2题 - 单选题
        print("  ✓ 填写第2题(单选题)...")
        wenjuan3(
            page, 
            question_number=2, 
            option_num=4,      # 4个选项
            weight=[1, 2, 3, 4]  # 权重,数字越大越容易被选中
        )
        
        # 示例: 填写第3题 - 多选题
        print("  ✓ 填写第3题(多选题)...")
        wenjuan4(
            page,
            question_number=3,
            option_num=5,      # 5个选项
            weight=[1, 1, 2, 1, 1],  # 权重
            choice_num=2       # 选择2个选项
        )
        
        # 示例: 填写第4题 - 量表题
        print("  ✓ 填写第4题(量表题)...")
        wenjuan5(
            page,
            q_num=4,
            option_num=5,      # 5分制量表
            weight=[1, 2, 3, 2, 1]  # 倾向中间值
        )
        
        # 示例: 填写第5题 - 简答题
        print("  ✓ 填写第5题(简答题)...")
        wenjuan8(
            page,
            question_number=5,
            text="这是一个测试答案,我认为这个产品非常好用,值得推荐给其他人。"
        )
        
        # 示例: 点击下一页
        print("  ✓ 点击下一页...")
        fany(page)
        
        time.sleep(random.uniform(2, 4))
        
        # ========== 5. 提交问卷 ==========
        print("\n[5/5] 提交问卷...")
        
        # 查找提交按钮
        try:
            submit_button = page.ele('#ctlNext', timeout=3)
            if submit_button:
                # 滚动到提交按钮
                page.run_js("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", submit_button)
                time.sleep(random.uniform(1, 2))
                
                # 模拟提交前的最后犹豫
                time.sleep(random.uniform(2, 5))
                
                # 使用智能点击提交
                smart_click(page, submit_button)
                
                print("  ✓ 问卷已提交!")
        except:
            print("  ⚠️  未找到提交按钮")
        
        # 等待查看结果
        time.sleep(5)
        
    except Exception as e:
        print(f"\n❌ 填写过程出错: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("测试完成!")
    print("=" * 60)
    
    # 不要立即关闭,可以手动检查
    input("\n按回车键关闭浏览器...")
    page.quit()


def test_detection_features():
    """
    测试反检测功能是否生效
    """
    print("\n" + "=" * 60)
    print("反检测功能测试")
    print("=" * 60)
    
    page = init_stealth_browser(headless=False)
    
    # 访问检测网站
    test_urls = [
        "https://bot.sannysoft.com/",  # 机器人检测
        "https://abrahamjuliot.github.io/creepjs/",  # 指纹检测
        "https://pixelscan.net/",  # 综合检测
    ]
    
    for i, url in enumerate(test_urls, 1):
        print(f"\n[{i}/{len(test_urls)}] 测试: {url}")
        try:
            page.get(url)
            time.sleep(5)
            
            # 检查 navigator.webdriver
            webdriver_value = page.run_js('return navigator.webdriver;')
            print(f"  navigator.webdriver: {webdriver_value}")
            
            # 检查 plugins
            plugins_count = page.run_js('return navigator.plugins.length;')
            print(f"  plugins 数量: {plugins_count}")
            
            # 检查 languages
            languages = page.run_js('return navigator.languages;')
            print(f"  languages: {languages}")
            
            print(f"  ✓ 请手动查看页面检测结果")
            input("  按回车继续下一个测试...")
            
        except Exception as e:
            print(f"  ❌ 测试失败: {e}")
    
    page.quit()
    print("\n测试完成!")


def batch_fill_questionnaires(url, count=5, proxy_list=None):
    """
    批量填写问卷
    Args:
        url: 问卷链接
        count: 填写次数
        proxy_list: 代理列表(可选)
    """
    print(f"\n开始批量填写问卷: {count} 次")
    
    success_count = 0
    fail_count = 0
    
    for i in range(count):
        print(f"\n{'='*60}")
        print(f"第 {i+1}/{count} 次填写")
        print(f"{'='*60}")
        
        # 随机选择代理
        proxy = None
        if proxy_list and len(proxy_list) > 0:
            proxy = random.choice(proxy_list)
            print(f"使用代理: {proxy}")
        
        try:
            # 初始化浏览器
            page = init_stealth_browser(headless=True, proxy=proxy)
            
            # 访问问卷
            page.get(url)
            time.sleep(random.uniform(3, 6))
            
            # 初始化反检测
            init_anti_detection(page)
            
            # TODO: 这里添加你的问卷填写逻辑
            # 例如:
            # wenjuan1(page, 1, ["答案1", "答案2"])
            # wenjuan3(page, 2, 4, [1,2,3,4])
            # ...
            
            # 提交
            submit_button = page.ele('#ctlNext', timeout=3)
            if submit_button:
                smart_click(page, submit_button)
                time.sleep(3)
                success_count += 1
                print(f"✅ 第 {i+1} 次填写成功!")
            else:
                fail_count += 1
                print(f"❌ 第 {i+1} 次填写失败: 未找到提交按钮")
            
            page.quit()
            
            # 随机间隔,避免频率过高
            if i < count - 1:
                interval = random.uniform(10, 30)
                print(f"等待 {interval:.1f} 秒后继续...")
                time.sleep(interval)
        
        except Exception as e:
            fail_count += 1
            print(f"❌ 第 {i+1} 次填写失败: {e}")
            try:
                page.quit()
            except:
                pass
    
    print(f"\n{'='*60}")
    print(f"批量填写完成!")
    print(f"成功: {success_count} 次")
    print(f"失败: {fail_count} 次")
    print(f"成功率: {success_count/count*100:.1f}%")
    print(f"{'='*60}")


if __name__ == '__main__':
    # 选择测试模式
    print("请选择测试模式:")
    print("1. 单次问卷填写测试")
    print("2. 反检测功能测试")
    print("3. 批量填写测试")
    
    choice = input("\n请输入选项 (1/2/3): ").strip()
    
    if choice == '1':
        test_questionnaire_filling()
    elif choice == '2':
        test_detection_features()
    elif choice == '3':
        url = input("请输入问卷链接: ").strip()
        count = int(input("请输入填写次数: ").strip())
        batch_fill_questionnaires(url, count)
    else:
        print("无效选项!")

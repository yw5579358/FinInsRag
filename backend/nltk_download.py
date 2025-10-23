import nltk
import os
import ssl
import urllib.request

# 设置代理
proxy_handler = urllib.request.ProxyHandler({
    'http': 'http://127.0.0.1:7897',
    'https': 'http://127.0.0.1:7897'
})
opener = urllib.request.build_opener(proxy_handler)
urllib.request.install_opener(opener)

# 禁用SSL验证
ssl._create_default_https_context = ssl._create_unverified_context

# 设置NLTK数据路径
nltk_data_dir = r'D:\wym\github\FinInsRag\nltk_data'
nltk.data.path.append(nltk_data_dir)

print('正在使用VPN代理下载NLTK数据到:', nltk_data_dir)
print('代理地址: 127.0.0.1:7897')

# 创建目录
if not os.path.exists(nltk_data_dir):
    os.makedirs(nltk_data_dir)

# 逐个下载，增加重试机制
def download_with_retry(download_func, name, max_retries=3):
    for i in range(max_retries):
        try:
            download_func()
            print(f'✓ {name} 下载完成')
            return True
        except Exception as e:
            print(f'✗ {name} 下载失败 (尝试 {i+1}/{max_retries}): {e}')
            if i == max_retries - 1:
                return False
    return False

print('正在下载NLTK数据...')

# 下载数据
download_with_retry(lambda: nltk.download('punkt', download_dir=nltk_data_dir), 'punkt')
download_with_retry(lambda: nltk.download('punkt_tab', download_dir=nltk_data_dir), 'punkt_tab')
download_with_retry(lambda: nltk.download('stopwords', download_dir=nltk_data_dir), 'stopwords')
download_with_retry(lambda: nltk.download('averaged_perceptron_tagger', download_dir=nltk_data_dir), 'averaged_perceptron_tagger')
download_with_retry(lambda: nltk.download('wordnet', download_dir=nltk_data_dir), 'wordnet')
download_with_retry(lambda: nltk.download('omw-1.4', download_dir=nltk_data_dir), 'omw-1.4')

print('NLTK数据下载完成！')
print(f'数据位置: {nltk_data_dir}')

# 验证下载结果
if os.path.exists(nltk_data_dir):
    print('目录内容:')
    for item in os.listdir(nltk_data_dir):
        print(f'  - {item}')
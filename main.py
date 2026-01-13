import sys
import os

# 서브모듈 경로를 파이썬 경로 리스트에 추가
submodule_path = os.path.join(os.path.dirname(__file__), 'third_party/turbodiffusion')
sys.path.append(submodule_path)

# 이제 turbodiffusion 내부의 모듈을 자유롭게 import 가능합니다.
# 예: from model_file import TurboModel
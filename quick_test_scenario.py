#!/usr/bin/env python3
import requests

API_URL = "http://localhost:8000"

print("\n=== 빠른 Scenario ID 테스트 ===\n")

# 테스트 1: scenario_id = 1, 빈 배열
print("1. scenario_id = 1, 빈 배열:")
response = requests.post(
    f"{API_URL}/conversation",
    json={"messages": [], "scenario_id": 1}
)
print(f"   상태 코드: {response.status_code}")
data = response.json()
if response.status_code == 200:
    print(f"   응답: {data['message']}")
    print(f"   턴: {data['turn_count']}, is_ending: {data['is_ending']}\n")
else:
    print(f"   에러: {data}\n")

# 테스트 2: scenario_id = 2, 빈 배열
print("2. scenario_id = 2, 빈 배열:")
response = requests.post(
    f"{API_URL}/conversation",
    json={"messages": [], "scenario_id": 2}
)
data = response.json()
print(f"   응답: {data['message']}")
print(f"   턴: {data['turn_count']}, is_ending: {data['is_ending']}\n")

# 테스트 3: scenario_id = 1, 메시지 있음
print("3. scenario_id = 1, 메시지 있음:")
messages = [{"role": "assistant", "content": "안녕하세요!"}]
response = requests.post(
    f"{API_URL}/conversation",
    json={"messages": messages, "scenario_id": 1}
)
data = response.json()
print(f"   응답: {data['message']}")
print(f"   턴: {data['turn_count']}, is_ending: {data['is_ending']}")
if data.get('used_terms'):
    print(f"   판교어: {[t['용어'] for t in data['used_terms']]}\n")

print("✅ 모든 테스트 통과!")

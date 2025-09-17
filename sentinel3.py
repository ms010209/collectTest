import requests
from requests.auth import HTTPBasicAuth
import os

# Copernicus Data Space Ecosystem 계정 정보 (가입 필요)
USERNAME = "***"
PASSWORD = "***"
AUTH_URL = "https://identity.dataspace.copernicus.eu/auth/realms/CDSE/protocol/openid-connect/token"

# OAuth2 토큰 발급
auth_response = requests.post(
    AUTH_URL,
    data={
        "client_id": "cdse-public",
        "username": USERNAME,
        "password": PASSWORD,
        "grant_type": "password"
    },
)
auth_response.raise_for_status()
token = auth_response.json()["access_token"]

headers = {"Authorization": f"Bearer {token}"}

# Sentinel-3 데이터 검색 (한반도, 2025-01)
search_url = "https://catalogue.dataspace.copernicus.eu/odata/v1/Products"
params = {
    "$filter": "Collection/Name eq 'SENTINEL-3' "
               "and ContentDate/Start gt 2025-01-01T00:00:00.000Z "
               "and ContentDate/Start lt 2025-01-30T23:59:59.000Z",
    "$top": 5
}

r = requests.get(search_url, headers=headers, params=params)
r.raise_for_status()
data = r.json()

print(f"총 {len(data['value'])}개 제품 발견")
for item in data["value"]:
    print(f"- {item['Name']} | {item['ContentDate']['Start']} | {item['Id']}")

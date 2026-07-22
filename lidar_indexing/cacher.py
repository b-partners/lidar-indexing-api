import os
from pathlib import Path
from urllib.parse import urlencode
import requests

class CacherApi:
    CACHER_API_URL ="https://f2oth64pknxavmnqrgtnzhh4xm0jldzv.lambda-url.eu-west-3.on.aws/cached-url"
    CACHER_API_KEY = os.environ['CACHER_API_KEY']

    def __init__(self):
        self.session = requests.Session()
        self.api_key = self.CACHER_API_KEY

    def cache(self, url: str, output_path: str):
        params = {
            "encodedUrl": url,
            "apiKey": self.api_key,
        }

        cacher_url = f"{self.CACHER_API_URL}?{urlencode(params)}"
        print(f"Calling Cacher API: {cacher_url}")

        response = self.session.get(cacher_url)
        response.raise_for_status()

        presigned_url = response.text
        if not presigned_url or not presigned_url.strip():
            print("Cacher API returned an empty presigned URL")
            return None

        print("Received presigned URL from Cacher API")
        return self.get(output_path, presigned_url)

    def get(self, output_path: str, url_downloadable: str) :
        response = self.session.get(url_downloadable, stream=True)
        response.raise_for_status()
        with open(output_path, "wb") as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        print(f"Saved to {output_path}")
        return output_path

# if __name__ == '__main__':
#     cacher_api = CacherApi()
#     cacher_api.cache("https://data.geopf.fr/telechargement/download/LiDARHD-NUALID/NUALHD_1-0__LAZ_LAMB93_LH_2025-01-21/LHD_FXX_0708_6710_PTS_LAMB93_IGN69.copc.laz", "LHD_FXX_0708_6710_PTS_LAMB93_IGN69.copc.laz")

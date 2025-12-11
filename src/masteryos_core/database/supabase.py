# app/services/supabase_client.py
import httpx
from app.core.config import settings
import mimetypes
from uuid import uuid4

class SupabaseAsyncClient:
    def __init__(self):
        self.base_url = f"{settings.SUPABASE_URL}/rest/v1"
        self.api_key = settings.SUPABASE_API_KEY
        self.headers = {
            "apikey": self.api_key,
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }
        self.client = httpx.AsyncClient(base_url=self.base_url, headers=self.headers)

    async def insert(self, table: str, data: dict):
        response = await self.client.post(f"/{table}", json=data)
        return response.json()

    async def select(self, table: str, params: dict = None):
        response = await self.client.get(f"/{table}", params=params)
        return response.json()
    
    async def update(self, table: str, key: str, key_value: str, data: dict):
        response = await self.client.patch(f"/{table}?{key}=eq.{key_value}", json=data)
        return response.json()
    
    async def delete(self, table: str, key: str, key_value: str):
        response = await self.client.delete(f"/{table}?{key}=eq.{key_value}")
        return response.json()
    
    async def delete_from_storage(self, bucket: str, filename: str):
        """
        Delete a file from Supabase storage
        """
        delete_url = f"{settings.SUPABASE_URL}/storage/v1/object/{bucket}/{filename}"
        headers = {
            "apikey": self.api_key,
            "Authorization": f"Bearer {self.api_key}",
        }

        async with httpx.AsyncClient() as client:
            response = await client.delete(delete_url, headers=headers)
            if response.status_code not in (200, 204):
                raise Exception(f"Delete failed: {response.status_code} - {response.text}")

    

    async def upload_to_storage(self, bucket: str, file: bytes, filename: str, content_type: str = None) -> str:
        upload_url = f"{settings.SUPABASE_URL}/storage/v1/object/{bucket}/{filename}"
        headers = {
            "apikey": self.api_key,
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": content_type or mimetypes.guess_type(filename)[0] or "application/octet-stream"
        }

        timeout = httpx.Timeout(connect=10, read=60, write=60, pool=60)
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.post(upload_url, content=file, headers=headers)
            if response.status_code != 200:
                raise Exception(f"Upload failed: {response.text}")
        
        return f"{settings.SUPABASE_URL}/storage/v1/object/public/{bucket}/{filename}"

    async def close(self):
        await self.client.aclose()


# Create a singleton instance
supabase_async_client = SupabaseAsyncClient()

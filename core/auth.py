from supabase import Client, create_client

from core.config import settings

supabase_url: str = settings.supabase_url
supabase_key: str = settings.supabase_key
supa: Client = create_client(supabase_url, supabase_key)

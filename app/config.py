from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    aws_access_key_id: str=''
    aws_secret_access_key: str=''
    aws_session_token: str=''
    aws_region: str='us-east-1'
    bedrock_chat_model: str='amazon-nova-light-v1:0'
    bedrock_embed_model: str='amazon.titan-embed-text-v2:0'
    pinecone_api_key: str=''
    pinecone_index: str='multiagent-system'
    pinecone_cloud: str='aws'
    pinecone_region: str='us-east-1'
    database_url: str=''
    riuse_api_key: str=''
    rius_service_name: str='multiagent-system'
    rius_capture_content: bool=False
    enablr_nemo: bool=True
    model_config: SettingsConfigDict = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()
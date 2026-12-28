from environs import Env
env = Env()
env.read_env()

token = env.str("TOKEN")
provider_token = env.str("PROVIDER_TOKEN")
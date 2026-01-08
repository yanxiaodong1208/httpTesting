import os.path
from comm.utils.yaml_util import yaml_read
import yaml

API_CONFIG = os.path.dirname(os.path.realpath(__file__))+'/apiConfig.yaml'
RUN_CONFIG = os.path.dirname(os.path.realpath(__file__))+'/runConfig.yaml'
api_content = yaml_read(API_CONFIG)
runtime_environment = yaml_read(RUN_CONFIG)['runtime_environment']

SCHEME = api_content[runtime_environment]['scheme']
HOST = api_content[runtime_environment]['host']
URL = f"{SCHEME}{HOST}"

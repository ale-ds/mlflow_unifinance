import os
import yaml

def load_config() -> dict:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    relative_path = os.path.join('..', '..', 'config', 'config.yaml')
    config_path = os.path.normpath(os.path.join(current_dir, relative_path))
    print(f"Loading config from: {config_path}")  # Log para depuração

    with open(config_path, 'rb') as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise TypeError("Config file content is not a dictionary. Please check the file format.")

    # Atualizar os caminhos dos arquivos para serem relativos ao diretório raiz do projeto
    root_dir = os.path.normpath(os.path.join(current_dir, '..', '..'))
    for key, value in config.items():
        if isinstance(value, str) and value.endswith('.csv'):
            config[key] = os.path.normpath(os.path.join(root_dir, 'data', 'raw', value))

    return config
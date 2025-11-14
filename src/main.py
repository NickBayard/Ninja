import argparse
from config import Config


def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '-c',
        '--config',
        default='config.yaml',
        type=Config.parse,
        help='YAML config file.',
    )
    return parser.parse_args()

def main(config: Config):
    print(config)

if __name__ == '__main__':
    args = get_args()
    main(args.config)
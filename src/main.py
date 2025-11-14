import argparse
from config import Config
from nma_site import Site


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
    site = Site(config.site_config)
    site.run()

if __name__ == '__main__':
    args = get_args()
    main(args.config)
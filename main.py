# main.py
import argparse
from importlib import import_module
from connectors.binance import BinanceConnector
from core.strategy_engine import StrategyEngine
from backtester.backtester import Backtester
from utils.config_loader import load_config

config = load_config()
symbol = config['bot']['symbol']
short = config['strategy']['short_window']
long = config['strategy']['long_window']
def load_strategy(strategy_name):
    mod = import_module(f"strategies.{strategy_name}")
    class_name = "".join(word.capitalize() for word in strategy_name.split('_')) + "Strategy"
    return getattr(mod, class_name)()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['backtest', 'paper', 'live'], default='paper')
    parser.add_argument('--strategy', default='moving_average')
    parser.add_argument('--broker', default='binance')
    args = parser.parse_args()

    strategy = load_strategy(args.strategy)
    connector = BinanceConnector()

    if args.mode == 'backtest':
        data = connector.fetch_data()
        bt = Backtester(data, strategy)
        portfolio = bt.run()
        print(f"Final Portfolio Value: {portfolio[-1]}")
    # Optional mode trigger for async loop
    elif args.mode == "loop":
        from utils.scheduler import run_scheduler
        run_scheduler()

    else:
        engine = StrategyEngine(connector, strategy, mode=args.mode)
        engine.run()

if __name__ == '__main__':
    main()

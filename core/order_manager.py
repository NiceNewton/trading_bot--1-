def execute_signals(self, signals: list):
    for signal in signals:
        symbol = signal['symbol']
        price = self.connector.fetch_data().iloc[-1]["close"]
        if self.risk_manager.should_stop_loss(price, symbol):
            self.logger.info(f"🛑 STOP LOSS triggered for {symbol}")
            self.connector.place_order(symbol, "SELL", qty=1)
            continue

        if signal['action'] == "BUY":
            self.risk_manager.record_buy_price(symbol, price)
        self.connector.place_order(symbol, signal['action'], qty=1, price=price)
        self.logger.info(f"📈 Executed {signal['action']} for {symbol} at {price}")
        
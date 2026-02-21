import MetaTrader5 as mt5

class MT5Connector:

    def __init__(self):
        mt5.initialize()

    def execute(self, decision):

        symbol = decision["symbol"]
        action = decision["action"]
        lot = decision["lot"]

        tick = mt5.symbol_info_tick(symbol)

        if action == "BUY":
            order_type = mt5.ORDER_TYPE_BUY
            price = tick.ask
        elif action == "SELL":
            order_type = mt5.ORDER_TYPE_SELL
            price = tick.bid
        else:
            return

        request = {
            "action": mt5.TRADE_ACTION_DEAL,
            "symbol": symbol,
            "volume": lot,
            "type": order_type,
            "price": price,
            "deviation": 20,
            "magic": 880001,
            "comment": "V8_RESEARCHER",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }

        result = mt5.order_send(request)
        print("Execution:", result)

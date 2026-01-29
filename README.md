# Binance Futures Testnet – Trading Bot (Python)

This project is a simplified trading bot built for the **Anything.ai internship assignment**.  
It interacts with the **Binance Futures Testnet (USDT-M)** using **Python + REST API**.

---

## 🚀 Features

- Place **MARKET** & **LIMIT** orders  
- Supports **BUY** and **SELL**  
- CLI interface using `argparse`  
- REST API implementation (no python-binance)  
- HMAC SHA256 signature generation  
- Strong validation (symbol, side, type, quantity, price)  
- Logging for:
  - API requests/responses  
  - Market orders → `logs/market_order.log`
  - Limit orders → `logs/limit_order.log`

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py            # Binance REST API client
│   ├── orders.py            # Market & Limit order functions
│   ├── validators.py        # Input validation
│   ├── logging_config.py    # Logging configuration
│
├── cli.py                   # CLI entry point
├── requirements.txt
├── README.md
│
└── logs/                    # Auto-generated after running orders
```

---

## 🔧 Setup Instructions

### 1. Clone the repository
```
git clone <your-repo-url>
cd trading_bot
```

### 2. Install dependencies
```
pip install -r requirements.txt
```

### 3. Add your Binance Testnet keys  
Inside `bot/client.py` update:

```python
API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"
```

### 4. Run the bot

#### ▶ Place a MARKET order
```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

#### ▶ Place a LIMIT order
```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

## 🧪 Example Output

Order summary + full order JSON response will be printed.

Log files will be generated:

```
logs/market_order.log
logs/limit_order.log
```

---

## 📝 Assumptions
- Testnet only (no real funds)
- USDT-M futures endpoints
- User provides valid symbols supported by Testnet
- Price precision depends on the symbol's exchange rules

---

## ✔ Deliverables Included
- Full source code  
- Clean folder structure  
- requirements.txt  
- Logging for MARKET + LIMIT orders  
- README with setup & run instructions  

---

## 📌 Author
Shalaka Rajesh Bajaj  
MCA Student – Python Developer (Internship Applicant)

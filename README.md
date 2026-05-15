# BGMI Server Stress Testing Bot - Telegram DDoS Bot

Authorized security testing tool for BGMI (Battlegrounds Mobile India) game server stress testing.

## ⚠️ Legal Disclaimer

This tool is intended **ONLY** for authorized security testing and penetration testing engagements. Users MUST have explicit written permission from the target owner before using this tool. Unauthorized use against any system is illegal and unethical.

**By using this tool, you agree to:**
- Only test systems you own or have explicit permission to test
- Comply with all applicable local, state, and federal laws
- Use this tool responsibly and ethically

## Features

- **Multiple Attack Methods**: UDP Flood, SYN Flood, HTTP Flood
- **Admin Controls**: Role-based access control
- **Real-time Monitoring**: Live attack status and statistics
- **Attack Scheduling**: Schedule attacks for specific times
- **Attack Logging**: Complete history with success rates
- **User Management**: Add/remove authorized users
- **Cooldown System**: Prevents abuse
- **Optimized for Railway.app**: 24/7 uptime deployment

## Commands

### Admin Commands
| Command | Description |
|---------|-------------|
| `/start` | Initialize the bot |
| `/attack <method> <ip> <port> <duration>` | Start an attack |
| `/stop` | Stop current attack |
| `/status` | Show attack status |
| `/methods` | List available attack methods |
| `/logs` | Show attack history |
| `/adduser <id>` | Add authorized user |
| `/removeuser <id>` | Remove user |
| `/schedule <time> <method> <ip> <port> <duration>` | Schedule attack |
| `/broadcast <message>` | Broadcast to users |
| `/stats` | Show bot statistics |

### User Commands
| Command | Description |
|---------|-------------|
| `/start` | Initialize the bot |
| `/help` | Show help menu |
| `/info` | Show bot information |
| `/methods` | List attack methods |
| `/myattacks` | Show your attack history |

## Attack Methods

| Method | Description | Default Port | Max Threads |
|--------|-------------|--------------|-------------|
| `udp` | UDP Flood - Effective for game servers | 17503 | 5000 |
| `syn` | SYN Flood - Consumes server connections | 80 | 3000 |
| `http` | HTTP Flood - Overwhelms web servers | 80 | 200 |

## Deployment

### Local Deployment

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/bgmi-stress-bot.git
   cd bgmi-stress-bot
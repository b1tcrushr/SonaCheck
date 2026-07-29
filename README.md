# sona study alerts

script that logs into the (wlu) sona systems participant portal + checks for new available research studies. if a potential study is found, it sends an alert notification w/ discord webhook.

---

## req & dependencies

- python 3.10+
- google chrome browser installed
- req'd python packages:
  ```bash
  pip install selenium requests webdriver-manager
  ```

---

## config

update the configuration constants at top of `sonaAlert.py`:

```python
SONA_USERNAME = "your_username"
SONA_PASSWORD = "your_password"
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/..."
SONA_ROLE_ID = "9999999999999999999"  # optional discord role ID to ping
```

---

## setup

### 1. macOS via cron

1. open terminal + open your user crontab editor:
   ```bash
   crontab -e
   ```

2. add a cron entry (using full paths to the python binary + script file):
   ```cron
   */15 * * * * /Library/Frameworks/Python.framework/Versions/3.10/bin/python3 /Users/rahnuma/Documents/scrip/sonaAlert.py >> /Users/rahnuma/Documents/scrip/sona_cron.log 2>&1
   ```

   * **schedule (`*/15 * * * *`)**: will run every 15 minutes.
   * **logging**: output + error logs are written to specified .log file i.e. `/Users/rahnuma/Documents/scrip/sona_cron.log`.

3. save + exit editor (w/ `vi`/`vim`, press `Esc`, type `:wq` + hit `Enter`)

> **disclaimer**: terminal (or `cron`) needs **full disk access** (enabled in *system settings > privacy & security > full disk access*)

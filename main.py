lsimport gc
import smtplib
import requests
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests
import json
import re
import operator
from email.message import EmailMessage
import ssl
from selenium.webdriver.chrome.options import Options
rk = "276d11d4-8902-4282-b639-22697fb5f006"

def getCookies(site,dat):
    url = 'https://coinalyze.net'
    chrome_options = Options()
    chrome_options.add_argument("--headless")


    driver = webdriver.Chrome(options=chrome_options)

    driver.get(url)

    time.sleep(2)

    cookies = driver.get_cookies()
    driver.quit()

    session = requests.Session()

    for cookie in cookies:
        session.cookies.set(cookie['name'], cookie['value'])

    # Convert cookies to a string
    cookie_str = '; '.join([f"{cookie['name']}={cookie['value']}" for cookie in cookies])

    url = site

    headers = {
        'Cookie': cookie_str,
        'Origin': 'https://coinalyze.net'

    }



    response = session.post(url, headers=headers, data=json.dumps(dat))
    return  response
def sendEmail(txt):
     email_sender = 'luigipierre50@gmail.com'
     pwd='qprcsjbigjsdzifu'
     receiver='pcarlluigi@yahoo.com'
     sujet='trading'
     body=txt
     em = EmailMessage()
     em['From'] = email_sender
     em['To'] = receiver
     em['Subject'] = sujet
     em.set_content(body)
     context = ssl.create_default_context()
     with smtplib.SMTP_SSL('smtp.gmail.com',465,context=context) as smtp:
         smtp.login(email_sender,pwd)
         smtp.sendmail(email_sender,receiver,em.as_string())
def get_from_to_Value():
    current_time = int(time.time())
    one_day_in_seconds = 24 * 60 * 60
    from_value = current_time - one_day_in_seconds
    to_value = current_time
    return from_value
def get_from_to_ToValue():
    current_time = int(time.time())
    one_day_in_seconds = 24 * 60 * 60
    from_value = current_time - one_day_in_seconds
    to_value = current_time
    return to_value
def checkBTCBitmexFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "BTCUSDT_PERP_PFR.0",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/',data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        print(numbers[-1])
        if numbers[-1] <= -0.0010:
            sendEmail('check btc Bitmex funding')

    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')
        sendEmail('change rk')

def chekBTCDeribitFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "BTC-PERPETUAL_FR.2",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        if numbers:  # Ajoutez cette vérification pour vous assurer que la liste n'est pas vide
            # print(numbers[-1])
            if numbers[-1] <= -0.0010:
                sendEmail('check btc deribit funding')
    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')

def checkBTCOKXFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "BTCUSD_PERP_PFR.3",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0010:
            sendEmail('check btc OKX funding')


    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')
def checkBTCBitmexLiquidation():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "BTCUSDT_PERP.0,BTCUSDT_PERP_LQB.0,BTCUSDT_PERP_LQS.0#liquidations",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        bar_data = response_json.get('barData', {})
        numbers = []

        for timestamp, inner_list in bar_data.items():
            for entry in inner_list:
                if entry[0] == 'BTCUSDT_PERP_LQB.0':
                    num = entry[1]
                    if num > 0:
                        numbers.append(num)
        if numbers:
            #print(numbers[-1])
            if abs(numbers[-1]) >= 5:
                sendEmail('check btc bitmex liquidation')
        else:
            print("No numbers found in the response")
    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')
def checkDeribitBTCliquidation():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "BTC-PERPETUAL.2,BTC-PERPETUAL_LQB.2,BTC-PERPETUAL_LQS.2#liquidations",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        bar_data = response_json.get('barData', {})
        numbers = []

        for timestamp, inner_list in bar_data.items():
            for entry in inner_list:
                if entry[0] == 'BTC-PERPETUAL_LQB.2':
                    num = entry[1]
                    if num > 0:
                        numbers.append(num)
        if numbers:
            #print(numbers[-1])
            if abs(numbers[-1]) >= 500000:
                sendEmail('check btc deribit liquidation')
        else:
            print("No numbers found in the response")
    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')

def checkOKXBTCLiquiadation():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "BTCUSDT_PERP.3,BTCUSDT_PERP_LQB.3,BTCUSDT_PERP_LQS.3#liquidations",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        bar_data = response_json.get('barData', {})
        numbers = []

        for timestamp, inner_list in bar_data.items():
            for entry in inner_list:
                if entry[0] == 'BTCUSDT_PERP_LQB.3':
                    num = entry[1]
                    if num > 0:
                        numbers.append(num)
        if numbers:
            #print(numbers[-1])
            if abs(numbers[-1]) >= 40:
                sendEmail('check btc okx liquidation')
        else:
            print("No numbers found in the response")
    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')
def checkETHKrakenFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "ETHUSD_PERP_PFR.K",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
            "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0010:
            sendEmail('check btc kraken funding eth')


    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')
def checkETHOKXFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "ETHUSDT_PERP_PFR.3",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0010:
            sendEmail('check btc okx funding eth')


    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')


def checkETHDeribitFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "ETH-PERPETUAL_FR.2",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0010:
            sendEmail('check btc deribit funding eth')


    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')



def checkLTCBitmexFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "LTCUSD_PERP_PFR.0",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check LTC Bitmex funding  USD big signal long')
def checKLTCBinanceFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "LTCUSD_PERP_PFR.A",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check LTC binance funding')

def checkXRPBitmexFundingUSD():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "XRPUSD_PERP_PFR.0",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)
        if numbers:
            #print(numbers[-1])
            if abs(numbers[-1]) <= -0.0001:
                sendEmail('check XRP Bitmex funding  USD big signal long')
        else:
            print("No numbers found in the response")
    else:
        print(f'Failed to perform the POST request. Status code: {rep.status_code}')

def checkDOGEHuobiFundingUSD():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "DOGEUSD_PERP_PFR.4",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0200:
            sendEmail('check DODGE Huobi  funding  USD')
def checkDOGEBitmexUSDTFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "DOGEUSDT_PERP_PFR.0",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check DODGE Bitmex  funding  USDT good signal for long')



def checkConfluxNetworkFundingUSDT():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "CFXUSDT_PERP_PFR.4",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check ConfluxNetwork Huobi  funding  USDT good signal for long')
def checkCFXOKXFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "CFXUSDT_PERP_PFR.3",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check ConfluxNetwork okx  funding')


def checkFilecoinBybitFundingUSDT():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "FILUSDT_PFR.6",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check Filecoin Bybit  funding  USDT good signal for long')
def checkLinearBybitFundingUSDT():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "LINAUSDT_PFR.6",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.0001:
            sendEmail('check Linear Bybit  funding  USDT good signal for long')
def checkSolanaBitmexFundingUSDT():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "SOLUSDT_PERP_PFR.0",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check Solana Bitmex  funding  USDT good signal for long and check Bitmex liquidation for confirmation')
def checkSolonaBinanceFundingPERPUSD():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "SOLUSD_PERP_PFR.A",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check Solana Binance  funding  perp USD ')
def checkSTXUSDTOkxFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "STXUSDT_PERP_PFR.3",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check STFX funding okx')
def checkHighBybitFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "HIGHUSDT_PFR.6",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check high funding bybit')
def checkOceanBybitFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "OCEANUSDT_PFR.6",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check ocean funding bybit')
def checkCELRUSDTBinanceFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "CELRUSDT_PERP_PFR.A",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check CELRUSDT funding binance')
def checkHOOKUSDTBybitFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "HOOKUSDT_PFR.6",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check HOOKUSDT funding Bybit')
def checkDOTUSDFundingBitmex():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "DOTUSD_PERP_PFR.0",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check DOTUSD funding Bitmex big signal long')
def checkARBUSDTFundingOKX():

    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "ARBUSDT_PERP_PFR.3",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check ARB funding OKX USDSWAP')
def checkRDNTUSDTFundingHuobi():

    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "RDNTUSDT_PERP_PFR.4",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check RDNT funding Huobi')
def checkTOMOUSDTBinanceFunding():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "TOMOUSDT_PERP_PFR.A",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= -0.001:
            sendEmail('check TOMO funding Binance')
def checkZILUSDTOKX():
    data = {
        "from": get_from_to_Value(),
        "to": get_from_to_ToValue(),
        "resolution": "60",
        "symbol": "ZILUSDT_PERP_PFR.3",
        "firstDataRequest": True,
        "symbolsForUsdConversion": [],
        "rk": rk
    }

    rep = getCookies('https://coinalyze.net/chart/getBars/', data)
    if rep.status_code == 200:
        response_json = rep.json()
        value_list = list(response_json.values())
        numbers = []

        for sublist in value_list:
            for inner_list in sublist:
                for number in inner_list:
                    if number is not None and number <= 500 and number != 0:
                        numbers.append(number)

        #print(numbers[-1])
        if numbers[-1] <= 0.0060:
            sendEmail('check ZILUSDT funding OKX')
while True:
    checkBTCBitmexFunding()
    chekBTCDeribitFunding()
    checkBTCOKXFunding()
    checkBTCBitmexLiquidation()
    checkDeribitBTCliquidation()
    checkOKXBTCLiquiadation()
    checkETHKrakenFunding()
    checkETHOKXFunding()
    checkETHDeribitFunding()
    checkLTCBitmexFunding()
    checKLTCBinanceFunding()
    checkXRPBitmexFundingUSD()
    checkDOGEHuobiFundingUSD()
    checkDOGEBitmexUSDTFunding()
    checkConfluxNetworkFundingUSDT()
    checkCFXOKXFunding()
    checkFilecoinBybitFundingUSDT()
    checkLinearBybitFundingUSDT()
    checkSolanaBitmexFundingUSDT()
    checkSolonaBinanceFundingPERPUSD()
    checkSTXUSDTOkxFunding()
    checkHighBybitFunding()
    checkOceanBybitFunding()
    checkCELRUSDTBinanceFunding()
    checkHOOKUSDTBybitFunding()
    checkDOTUSDFundingBitmex()
    checkARBUSDTFundingOKX()
    checkRDNTUSDTFundingHuobi()
    checkTOMOUSDTBinanceFunding()
    checkZILUSDTOKX()
    time.sleep(900)  # Pause for 900 seconds (15 minutes) before repeating
    gc.collect()
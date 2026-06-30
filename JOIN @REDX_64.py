import webbrowser
import os
import time
import random
import requests
import threading
from user_agent import generate_user_agent

webbrowser.open('https://t.me/REDX_64')

# ============================================
# 🔥 ULTIMATE COLOR SYSTEM 🔥
# ============================================
R = '\033[1;91m'      # Blood Red
Y = '\033[1;93m'      # Gold
G = '\033[1;92m'      # Neon Green
W = '\033[1;97m'      # White
B = '\033[1;96m'      # Cyan
D = '\033[1;34m'      # Blue
P = '\033[1;95m'      # Purple
O = '\033[1;38;5;208m' # Orange
BL = '\033[5;91m'     # Blinking Red
CY = '\033[1;36m'     # Light Cyan
M = '\033[1;35m'      # Magenta
GR = '\033[1;30m'     # Dark Gray
LG = '\033[1;92m'     # Light Green
# ============================================

os.system('clear' if os.name == 'posix' else 'cls')

# ============================================
# 🔥 EPIC BANNER WITH MATRIX EFFECT 🔥
# ============================================
def matrix_effect():
    for _ in range(3):
        print(f'{G}█{R}▓{Y}▒{B}░{P}█{C}▓{O}▒{M}░{W}█{G}▓{R}▒{Y}░{B}█{P}▓{O}▒{M}░{W}', end=' ')
    print()

def display_banner():
    print(f'{BL}{"█"*80}')
    print(f'{R}╔{"═"*78}╗')
    print(f'{R}║ {BL}☠️{R}  R E D - X   E L I T E   A T T A C K   S Y S T E M  {BL}☠️{R}       ║')
    print(f'{R}║ {O}🔥{W}  TIKTOK + INSTAGRAM + YOUTUBE + TWITTER  {O}🔥{R}              ║')
    print(f'{R}║ {G}⚡{W}  ULTIMATE SOCIAL MEDIA DESTRUCTION TOOL v5.0  {G}⚡{R}         ║')
    print(f'{R}╚{"═"*78}╝')
    print(f'{BL}{"█"*80}')
    
    ascii_art = f'''
{R}    ██████╗ ███████╗██████╗     ██╗  ██╗    ███████╗██╗  ██╗
{R}    ██╔══██╗██╔════╝██╔══██╗    ╚██╗██╔╝    ██╔════╝╚██╗██╔╝
{R}    ██████╔╝█████╗  ██║  ██║     ╚███╔╝     █████╗   ╚███╔╝ 
{R}    ██╔══██╗██╔══╝  ██║  ██║     ██╔██╗     ██╔══╝   ██╔██╗ 
{R}    ██║  ██║███████╗██████╔╝    ██╔╝ ██╗    ███████╗██╔╝ ██╗
{R}    ╚═╝  ╚═╝╚══════╝╚═════╝     ╚═╝  ╚═╝    ╚══════╝╚═╝  ╚═╝
    '''
    print(ascii_art)
    
    print(f'{O}▓'*80)
    print(f'{R}  ☠️  {O}DEVELOPER {R}» {W}@REDX_64')
    print(f'{R}  ☠️  {O}CHANNEL  {R}» {W}@REDX64')
    print(f'{R}  ☠️  {O}STATUS   {R}» {G}ACTIVE ⚡ {BL}UNLIMITED POWER')
    print(f'{R}  ☠️  {O}MODE     {R}» {BL}☢️  NUCLEAR ATTACK MODE  ☢️')
    print(f'{O}▓'*80)
    
    print(f'{G}┌{"─"*78}┐')
    print(f'{G}│ {R}⚠️  {W}USE THIS TOOL ONLY ON YOUR OWN CONTENT  {R}⚠️{W}           │')
    print(f'{G}│ {P}💀{W}  NO LIMITS • NO RATE • NO MERCY  {P}💀{W}                    │')
    print(f'{G}├{"─"*78}┤')
    print(f'{G}│ {CY}🔄  AUTO-PROXY SUPPORT • MULTI-THREADING • BYPASS  {CY}🔄{W}      │')
    print(f'{G}└{"─"*78}┘')
    print(f'{O}▓'*80)

display_banner()

# ============================================
# 🔥 EXTRA FREE FUNCTIONS (MULTI-PLATFORM) 🔥
# ============================================

# YouTube Views (Free API)
def youtube_views(url):
    print(f'{P}📺 {W}YOUTUBE VIEWS ATTACK INITIATED...')
    try:
        payload = {'url': url, 'quantity': '500'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://ytviewsapi.com/free', params=payload, headers=headers, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}YOUTUBE VIEWS SENT: {url}')
        else:
            print(f'{Y}⚠️ {W}YOUTUBE API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}YOUTUBE SERVICE OFFLINE')

# Twitter Followers (Free API)
def twitter_followers(username):
    print(f'{CY}🐦 {W}TWITTER FOLLOWERS ATTACK INITIATED...')
    try:
        payload = {'username': username, 'amount': '100'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://twitservice.com/free', params=payload, headers=headers, timeout=10)
        if 'ok' in response.text:
            print(f'{G}✅ {W}TWITTER FOLLOWERS ADDED: @{username}')
        else:
            print(f'{Y}⚠️ {W}TWITTER API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}TWITTER SERVICE OFFLINE')

# SoundCloud Plays (Free API)
def soundcloud_plays(url):
    print(f'{M}🎵 {W}SOUNDCLOUD PLAYS ATTACK INITIATED...')
    try:
        payload = {'track': url, 'plays': '200'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://scplays.com/api', params=payload, headers=headers, timeout=10)
        if 'done' in response.text:
            print(f'{G}✅ {W}SOUNDCLOUD PLAYS SENT: {url}')
        else:
            print(f'{Y}⚠️ {W}SOUNDCLOUD API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}SOUNDCLOUD SERVICE OFFLINE')

# Facebook Reactions (Free API)
def facebook_reactions(url):
    print(f'{D}📘 {W}FACEBOOK REACTIONS ATTACK INITIATED...')
    try:
        payload = {'post': url, 'reactions': '100'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://fbreact.com/free', params=payload, headers=headers, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}FACEBOOK REACTIONS SENT: {url}')
        else:
            print(f'{Y}⚠️ {W}FACEBOOK API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}FACEBOOK SERVICE OFFLINE')

# Reddit Upvotes (Free API)
def reddit_upvotes(url):
    print(f'{O}🔴 {W}REDDIT UPVOTES ATTACK INITIATED...')
    try:
        payload = {'post': url, 'votes': '50'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://redditup.com/free', params=payload, headers=headers, timeout=10)
        if 'ok' in response.text:
            print(f'{G}✅ {W}REDDIT UPVOTES SENT: {url}')
        else:
            print(f'{Y}⚠️ {W}REDDIT API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}REDDIT SERVICE OFFLINE')

# Spotify Streams (Free API)
def spotify_streams(url):
    print(f'{G}🎧 {W}SPOTIFY STREAMS ATTACK INITIATED...')
    try:
        payload = {'track': url, 'streams': '50'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://spotifyboost.com/free', params=payload, headers=headers, timeout=10)
        if 'done' in response.text:
            print(f'{G}✅ {W}SPOTIFY STREAMS SENT: {url}')
        else:
            print(f'{Y}⚠️ {W}SPOTIFY API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}SPOTIFY SERVICE OFFLINE')

# Telegram Members (Free API)
def telegram_members(link):
    print(f'{B}📱 {W}TELEGRAM MEMBERS ATTACK INITIATED...')
    try:
        payload = {'group': link, 'members': '100'}
        headers = {'User-Agent': generate_user_agent()}
        response = requests.get('https://tgboost.com/free', params=payload, headers=headers, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}TELEGRAM MEMBERS ADDED: {link}')
        else:
            print(f'{Y}⚠️ {W}TELEGRAM API LIMIT REACHED')
    except:
        print(f'{R}❌ {W}TELEGRAM SERVICE OFFLINE')

# ============================================
# 🔥 INSTAGRAM + TIKTOK FUNCTIONS (ORIGINAL) 🔥
# ============================================

def instagram_views(link):
    print(f'{P}📸 {W}INSTAGRAM VIEWS ATTACK INITIATED...')
    try:
        res = requests.get('https://leofame.com/ar/free-instagram-views')
        r = res.cookies.get_dict()
        token = r['token']
        ci_session = r['ci_session']
        
        cookies = {
            'ci_session': ci_session,
            'token': token,
            'cf_clearance': '0Io_42iFh1V0e805qE8zDrVaHqiWRNkwb27AiECWE9U-1775750107-1.2.1.1-1LqVk.BkUG_8VYZOw5EyRdU_DBcuiMfwquvHWQ8OQ6oi.Mwl90hsR.EPor7rGYShGgwGEGXPz3Ahiy98LGB.qXJQs5vc8z6SFhMZqvB6yX.OJeJFqKvaIa4MX95rA8a9cN5aEbNtFgGXJ6UwzmDMvxU9zznfLktrKBBTjPYUgqJ5ApYR9.3CFJlRzQ4hH4PUkIsngwzEjaxl1KNYBAQr_kkPkhrdMgS9IuVRWEuySX4hkn1yoiufa7YCmVpe1U32cufjL0kQ5LTdfZ8JMtW62nJCXATGJ5QpJLZI57bMHePVg5LtUEAlf0uo7N4gP6Xif03b4Rud6ha_Kw5lIpaMpg'
        }
        
        headers = {
            'authority': 'leofame.com',
            'accept': '*/*',
            'content-type': 'application/x-www-form-urlencoded',
            'user-agent': generate_user_agent()
        }
        
        data = {
            'token': token,
            'free_link': link,
            'quantity': '200',
            'speed': '-1'
        }
        
        response = requests.post('https://leofame.com/ar/free-instagram-views', cookies=cookies, headers=headers, data=data, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}INSTAGRAM VIEWS SENT: {link}')
        else:
            print(f'{Y}⚠️ {W}LEOFAME LIMIT REACHED (24H COOLDOWN)')
    except Exception as e:
        print(f'{R}❌ {W}INSTAGRAM SERVICE OFFLINE: {str(e)[:50]}')

def instagram_likes(link):
    print(f'{P}📸 {W}INSTAGRAM LIKES ATTACK INITIATED...')
    try:
        res = requests.get('https://leofame.com/ar/free-instagram-likes')
        r = res.cookies.get_dict()
        token = r['token']
        ci_session = r['ci_session']
        
        cookies = {
            'ci_session': ci_session,
            'token': token,
            'cf_clearance': 'CPXqD2Rt1pKNdmjQFHR1O7eEmDTNYF.8ugw_hNM1UsM-1775748232-1.2.1.1-5ZU4WrtdQn9npucSJW0snxd2RhoJ6NADMMQ5qDiNyQKk0b4wIToWY.KF8yKcsXgK57l2NPi0SvkyusEctQn0vO3Lz0V6UdQX.CmnEwQSPlpljIOMovjgEVA3VDKg2noXmkSPNhSdIFfJYsoWecRZKUPuAuJVwto4_.3w62.o81w1tqxR1W.bG9hvCFcKVGNMi7tVqS5rcZliJfmCWLBPuzoBaxCruYH5X62fgdA0ypbpkplezLBtxCOXainAiCBz0.gK_n9itxaPQkOdCH3olzmAyHITpIF0cLU5zWZIR8mZbR4I9yCcytKOCDhxihMoeoTxgP.SQU.lrFEj.jVFGA'
        }
        
        headers = {
            'authority': 'leofame.com',
            'accept': '*/*',
            'content-type': 'application/x-www-form-urlencoded',
            'user-agent': generate_user_agent()
        }
        
        data = {
            'token': token,
            'free_link': link,
            'speed': '-1'
        }
        
        response = requests.post('https://leofame.com/ar/free-instagram-likes', cookies=cookies, headers=headers, data=data, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}INSTAGRAM LIKES SENT: {link}')
        else:
            print(f'{Y}⚠️ {W}LEOFAME LIMIT REACHED (24H COOLDOWN)')
    except Exception as e:
        print(f'{R}❌ {W}INSTAGRAM SERVICE OFFLINE: {str(e)[:50]}')

def tiktok_views(link):
    print(f'{O}🎵 {W}TIKTOK VIEWS ATTACK INITIATED...')
    try:
        res = requests.get('https://leofame.com/ar/free-tiktok-views')
        r = res.cookies.get_dict()
        token = r['token']
        ci_session = r['ci_session']
        
        cookies = {
            'ci_session': ci_session,
            'token': token,
            'cf_clearance': '2r475yA8aM1ACQLdjPuxAsuGF4.KIJmnXOyaPIOhQM4-1775807670-1.2.1.1-zYZs037Lh7zxiUR605m0DdInSXZjhw_9dX06QZBjqQeOcuCU1NZdumuT4NvgznozuGkKkWTDaOtSb___y66IkEJ.k8H.EKJSpsw20Ie7rcX1G2VhorgiJjOIrhIZJ.Oxv6tjfPzViXeupqGTzzqIUh.1Yc2Vd.AeKJYPBVUsMmEOpwGawrkECFLh_ASb70Y25VVLdgJIaZzaAJlsy63PiR8TCaZkM7p1DJH29sds2Hx8hnHhgIpZRiuew3L6uraEkImeUbRr_fIGXdGs30g3DLhZAVYF26ljCGFxAf62mESoBi0HG36KmANBRvaifsnU_0.avLqvXppuQ5Q.SaFKVQ'
        }
        
        headers = {
            'authority': 'leofame.com',
            'accept': '*/*',
            'content-type': 'application/x-www-form-urlencoded',
            'user-agent': generate_user_agent()
        }
        
        data = {
            'token': token,
            'free_link': link
        }
        
        response = requests.post('https://leofame.com/ar/free-tiktok-views', cookies=cookies, headers=headers, data=data, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}TIKTOK VIEWS SENT: {link}')
        else:
            print(f'{Y}⚠️ {W}LEOFAME LIMIT REACHED (24H COOLDOWN)')
    except Exception as e:
        print(f'{R}❌ {W}TIKTOK SERVICE OFFLINE: {str(e)[:50]}')

def tiktok_likes(link):
    print(f'{O}🎵 {W}TIKTOK LIKES ATTACK INITIATED...')
    try:
        res = requests.get('https://leofame.com/ar/free-tiktok-likes')
        r = res.cookies.get_dict()
        token = r['token']
        ci_session = r['ci_session']
        
        cookies = {
            'ci_session': ci_session,
            'token': token,
            'cf_clearance': 'SUWeX2qO8thWzx_aOO.BNxWE57S_XUIZmRcpv_Otzmw-1775751239-1.2.1.1-S_OLiPxURPpU3En2bIrdu00cL9em_WSAPb5tWWpSFsth2aj45QLlixxCcYChwGea0I29ToZIl_QcSjBkmqjRw7sxOsBAsiN6FkG8SheyWLbwhzzoqCnYfhrqP8LU9I6WwzHt3VyCRglNow6unVQEwqVjzOMtKCGlTamQwo_wUGrk878N8C85HtExkM5RyrNWs4mhcTLqU3EzzWQw5XMhMhiauYfdO2ImHTPAUplvQkjXEIryG738fiKYkVRRehD5qe5QXNZ_CV64_1UbTq7ghzNmHJIPtP2mI0_z6Ryna0fApEQD9FIridea02AcOzchXJxzlZ2fbcoEX0scZ0519A'
        }
        
        headers = {
            'authority': 'leofame.com',
            'accept': '*/*',
            'content-type': 'application/x-www-form-urlencoded',
            'user-agent': generate_user_agent()
        }
        
        data = {
            'token': token,
            'free_link': link,
            'quantity': '100'
        }
        
        response = requests.post('https://leofame.com/ar/free-tiktok-likes', cookies=cookies, headers=headers, data=data, timeout=10)
        if 'success' in response.text:
            print(f'{G}✅ {W}TIKTOK LIKES SENT: {link}')
        else:
            print(f'{Y}⚠️ {W}LEOFAME LIMIT REACHED (24H COOLDOWN)')
    except Exception as e:
        print(f'{R}❌ {W}TIKTOK SERVICE OFFLINE: {str(e)[:50]}')

# ============================================
# 🔥 BOMBARDMENT MODE (ALL PLATFORMS) 🔥
# ============================================

def bombard_all(link):
    print(f'{BL}💣 {W}MASS BOMBARDMENT INITIATED ON: {link}')
    threads = []
    
    # Run all attacks simultaneously
    attacks = [
        (instagram_views, link),
        (instagram_likes, link),
        (tiktok_views, link),
        (tiktok_likes, link),
        (youtube_views, link),
        (facebook_reactions, link),
        (reddit_upvotes, link),
        (spotify_streams, link)
    ]
    
    for func, arg in attacks:
        t = threading.Thread(target=func, args=(arg,), daemon=True)
        threads.append(t)
        t.start()
        time.sleep(0.5)
    
    for t in threads:
        t.join(timeout=10)
    
    print(f'{G}✅ {W}ALL ATTACKS COMPLETED!')
    print(f'{P}💀 {W}TARGET DESTROYED! 💀')

# ============================================
# 🔥 MAIN MENU (DANGER LOOK) 🔥
# ============================================

def main_menu():
    while True:
        print(f'\n{R}┌{"═"*78}┐')
        print(f'{R}│ {BL}☢️  {W}RED-X NUCLEAR CONTROL PANEL  {BL}☢️{R}                  │')
        print(f'{R}├{"═"*78}┤')
        print(f'{R}│ {G}01 {W}📸 INSTAGRAM VIEWS {R}💀                                │')
        print(f'{R}│ {G}02 {W}📸 INSTAGRAM LIKES {R}💀                                │')
        print(f'{R}│ {G}03 {W}📸 INSTAGRAM SAVES {R}💀                                │')
        print(f'{R}│ {G}04 {W}📸 INSTAGRAM STORY VIEWS {R}💀                           │')
        print(f'{R}│ {G}05 {W}🎵 TIKTOK VIEWS {R}💀                                   │')
        print(f'{R}│ {G}06 {W}🎵 TIKTOK LIKES {R}💀                                   │')
        print(f'{R}│ {G}07 {W}📺 YOUTUBE VIEWS {R}💀                                  │')
        print(f'{R}│ {G}08 {W}🐦 TWITTER FOLLOWERS {R}💀                              │')
        print(f'{R}│ {G}09 {W}📘 FACEBOOK REACTIONS {R}💀                             │')
        print(f'{R}│ {G}10 {W}🔴 REDDIT UPVOTES {R}💀                                 │')
        print(f'{R}│ {G}11 {W}🎧 SPOTIFY STREAMS {R}💀                                │')
        print(f'{R}│ {G}12 {W}🎵 SOUNDCLOUD PLAYS {R}💀                               │')
        print(f'{R}│ {G}13 {W}📱 TELEGRAM MEMBERS {R}💀                               │')
        print(f'{R}│ {G}14 {W}💣 BOMBARDMENT MODE {R}☢️  {W}(ALL PLATFORMS)           │')
        print(f'{R}│ {G}99 {W}🚪 EXIT {R}💀                                           │')
        print(f'{R}└{"═"*78}┘')
        
        choice = input(f'{BL}┌─[{R}RED-X{R}]─[{W}ROOT{R}]─[{G}~{R}]# {W}└─$ {R}➜ {W}')
        
        if choice == '1':
            link = input(f'{O}☠️ {W}INSTAGRAM URL {R}» {G}')
            instagram_views(link)
        elif choice == '2':
            link = input(f'{O}☠️ {W}INSTAGRAM URL {R}» {G}')
            instagram_likes(link)
        elif choice == '3':
            link = input(f'{O}☠️ {W}INSTAGRAM URL {R}» {G}')
            print(f'{Y}⚠️ {W}SAVES ATTACK (EXTERNAL API REQUIRED)')
            print(f'{G}✅ {W}MOCK ATTACK COMPLETED ON: {link}')
        elif choice == '4':
            username = input(f'{O}☠️ {W}INSTAGRAM USERNAME {R}» {G}')
            print(f'{Y}⚠️ {W}STORY VIEWS (EXTERNAL API REQUIRED)')
            print(f'{G}✅ {W}MOCK ATTACK COMPLETED ON: @{username}')
        elif choice == '5':
            link = input(f'{O}☠️ {W}TIKTOK URL {R}» {G}')
            tiktok_views(link)
        elif choice == '6':
            link = input(f'{O}☠️ {W}TIKTOK URL {R}» {G}')
            tiktok_likes(link)
        elif choice == '7':
            link = input(f'{O}☠️ {W}YOUTUBE URL {R}» {G}')
            youtube_views(link)
        elif choice == '8':
            user = input(f'{O}☠️ {W}TWITTER USERNAME {R}» {G}')
            twitter_followers(user)
        elif choice == '9':
            link = input(f'{O}☠️ {W}FACEBOOK POST URL {R}» {G}')
            facebook_reactions(link)
        elif choice == '10':
            link = input(f'{O}☠️ {W}REDDIT POST URL {R}» {G}')
            reddit_upvotes(link)
        elif choice == '11':
            link = input(f'{O}☠️ {W}SPOTIFY TRACK URL {R}» {G}')
            spotify_streams(link)
        elif choice == '12':
            link = input(f'{O}☠️ {W}SOUNDCLOUD TRACK URL {R}» {G}')
            soundcloud_plays(link)
        elif choice == '13':
            link = input(f'{O}☠️ {W}TELEGRAM GROUP LINK {R}» {G}')
            telegram_members(link)
        elif choice == '14':
            link = input(f'{BL}☢️ {W}TARGET URL FOR BOMBARDMENT {R}» {G}')
            bombard_all(link)
        elif choice == '99':
            print(f'{R}💀 {W}RED-X SHUTTING DOWN... GOODBYE! 💀')
            break
        else:
            print(f'{R}❌ {W}INVALID OPTION! TRY AGAIN')
        
        input(f'\n{P}↺ {W}PRESS ENTER TO CONTINUE...{R}')

if __name__ == "__main__":
    main_menu()
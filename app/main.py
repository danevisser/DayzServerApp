import os
from flask import Flask, jsonify, request, send_from_directory
from app.server_manager import ServerManager
from app.steamcmd import download_workshop_item, steamcmd_available
from app.scheduler import ManagerScheduler
import threading

app = Flask(__name__, static_folder='../web/static', static_url_path='/')

# Configuration via env
DAYZ_SERVER_PATH = os.environ.get('DAYZ_SERVER_PATH', '/path/to/DayZServer_x64')
MOD_APPID = os.environ.get('DAYZ_MOD_APPID')  # optional: game/app id for workshop

server_mgr = ServerManager(DAYZ_SERVER_PATH)
scheduler = ManagerScheduler()


@app.route('/')
def index():
    return app.send_static_file('index.html')


@app.route('/api/start', methods=['POST'])
def api_start():
    data = request.json or {}
    args = data.get('args')
    ok, msg = server_mgr.start(args=args)
    return jsonify({'ok': ok, 'msg': msg})


@app.route('/api/stop', methods=['POST'])
def api_stop():
    ok, msg = server_mgr.stop()
    return jsonify({'ok': ok, 'msg': msg})


@app.route('/api/status')
def api_status():
    return jsonify(server_mgr.status())


@app.route('/api/stats')
def api_stats():
    return jsonify(server_mgr.get_stats())


@app.route('/api/mods/download', methods=['POST'])
def api_mods_download():
    data = request.json or {}
    itemid = data.get('itemid')
    appid = data.get('appid') or MOD_APPID
    if not itemid or not appid:
        return jsonify({'ok': False, 'msg': 'appid and itemid required'}), 400
    ok, out = download_workshop_item(int(appid), int(itemid), install_dir='mods')
    return jsonify({'ok': ok, 'out': out})


def periodic_check_updates():
    # Placeholder job. Integrate with Steam Web API or workshop manifests as needed.
    print('Periodic check for updates: TODO')


def start_scheduler():
    scheduler.add_interval_job(periodic_check_updates, minutes=10, id='check_updates')
    scheduler.start()


if __name__ == '__main__':
    start_scheduler()
    app.run(host='0.0.0.0', port=5000)

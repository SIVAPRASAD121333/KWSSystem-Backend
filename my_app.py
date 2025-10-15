import os
import subprocess
# import django
from pydub import AudioSegment
from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin
# from kwsapp.views import process_audio_bng, process_audio_man, process_audio_miz

ROOT='./'
# import sys
# SYSTEM_PATH=ROOT+'KWS_V_bng/'
# SYSTEM_PATH=ROOT+'KWS_V_man/'
# SYSTEM_PATH=ROOT+'KWS_V_miz/'
# sys.path.append(SYSTEM_PATH)
# sys.path.append(SYSTEM_PATH)
# sys.path.append(SYSTEM_PATH)

import KWS_V_bng.KWS_denseNet_bng as KWS_bng
import KWS_V_man.KWS_denseNet_man as KWS_man
import KWS_V_miz.KWS_denseNet_miz as KWS_miz

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'KWSSystem.settings')
# django.setup()

app = Flask(__name__)
CORS(app)

ROOT='./'
os.makedirs(ROOT+'rec',exist_ok=True)

@app.route('/flask_process_audio_bng', methods=['POST'])
@cross_origin()
def flask_process_audio_bng():
    # return process_audio_bng(request)
    if request.method == 'POST' and request.files.get('audio_data'):
        audio_file = request.files['audio_data']
        # size = audio_file.size
        input_data = audio_file.read()
        output_name = audio_file.name + ".wav"

        # Specify the path where you want to save the uploaded file on the server
        save_path = ROOT+"rec/"+output_name

        # Write the file content to the specified save path
        with open(save_path, 'wb') as output_file:
            output_file.write(input_data)
        try:  
            output_file_path = save_path+'.wav'
            audio = AudioSegment.from_file(save_path)
            # sample_width = 4  # 32 bits is 4 bytes
            # sample_rate = 8000
            sample_width = 2  # 32 bits is 4 bytes
            sample_rate = 16000
            converted_audio = audio.set_sample_width(sample_width).set_frame_rate(sample_rate)

            converted_audio.export(output_file_path, format="wav")


            result_str,result_conf = KWS_bng.main(output_file_path)
            print("Output of the script:\n", result_str)
            return jsonify({'status': 'success', 'result': result_str, 'conf': result_conf}), 200

        except subprocess.CalledProcessError as e: 
            print("Error occurred:", e)
            return jsonify({'status': 'Audio processing error', 'message': str(e)}), 400


        
    else:
        return jsonify({'status': 'error', 'message': 'Invalid request'}),500

@app.route('/flask_process_audio_man', methods=['POST'])
@cross_origin()
def flask_process_audio_man():
    # return process_audio_man(request)
    if request.method == 'POST' and request.files.get('audio_data'):
        audio_file = request.files['audio_data']
        # size = audio_file.size
        input_data = audio_file.read()
        output_name = audio_file.name + ".wav"

        # Specify the path where you want to save the uploaded file on the server
        save_path = ROOT+"rec/"+output_name

        # Write the file content to the specified save path
        with open(save_path, 'wb') as output_file:
            output_file.write(input_data)
        try:  
            output_file_path = save_path+'.wav'
            audio = AudioSegment.from_file(save_path)
            # sample_width = 4  # 32 bits is 4 bytes
            # sample_rate = 8000
            sample_width = 2  # 32 bits is 4 bytes
            sample_rate = 16000
            converted_audio = audio.set_sample_width(sample_width).set_frame_rate(sample_rate)

            converted_audio.export(output_file_path, format="wav")


            result_str,result_conf = KWS_man.main(output_file_path)
            print("Output of the script:\n", result_str)
            return jsonify({'status': 'success', 'result': result_str, 'conf': result_conf}), 200

        except subprocess.CalledProcessError as e: 
            print("Error occurred:", e)
            return jsonify({'status': 'Audio processing error', 'message': str(e)}), 400
        
    else:
        return jsonify({'status': 'error', 'message': 'Invalid request'}),500

@app.route('/flask_process_audio_miz', methods=['POST'])
@cross_origin()
def flask_process_audio_miz():
    # return process_audio_miz(request)
    if request.method == 'POST' and request.files.get('audio_data'):
        audio_file = request.files['audio_data']
        # size = audio_file.size
        input_data = audio_file.read()
        output_name = audio_file.name + ".wav"

        # Specify the path where you want to save the uploaded file on the server
        save_path = ROOT+"rec/"+output_name

        # Write the file content to the specified save path
        with open(save_path, 'wb') as output_file:
            output_file.write(input_data)
        try:  
            output_file_path = save_path+'.wav'
            audio = AudioSegment.from_file(save_path)
            # sample_width = 4  # 32 bits is 4 bytes
            # sample_rate = 8000
            sample_width = 2  # 32 bits is 4 bytes
            sample_rate = 16000
            converted_audio = audio.set_sample_width(sample_width).set_frame_rate(sample_rate)

            converted_audio.export(output_file_path, format="wav")


            result_str,result_conf = KWS_miz.main(output_file_path)
            print("Output of the script:\n", result_str)
            return jsonify({'status': 'success', 'result': result_str, 'conf': result_conf}), 200

        except subprocess.CalledProcessError as e: 
            print("Error occurred:", e)
            return jsonify({'status': 'Audio processing error', 'message': str(e)}), 400
        
    else:
        return jsonify({'status': 'error', 'message': 'Invalid request'}), 500

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5001)

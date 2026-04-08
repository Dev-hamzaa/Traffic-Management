from flask import Blueprint, Response, render_template, redirect, jsonify, request, url_for
from controllers.user import  login_user_function
from models.user import User
from prototype_stream import prototype_stream

main = Blueprint('main', __name__)

@main.route('/', methods=['GET'])
def home():
    return render_template('index.html')


@main.route('/login', methods=['POST'])
def login_user():
    result = login_user_function()
    if result['status'] == 'success':
        return jsonify(result)
    return jsonify(result)

@main.route('/admin', methods=['GET'])
def admin_dashboard():
    user_name = request.args.get('user_name')
    if not user_name:
        return redirect('/')
    return render_template('admin.html', name=user_name)


@main.route('/admin-prototype', methods=['GET'])
def admin_prototype():
    user_name = request.args.get('user_name', 'Prototype User')
    stream_ready, stream_message = prototype_stream.get_status()
    active_video_label = prototype_stream.get_active_video_label()
    using_uploaded_video = active_video_label.startswith('static/uploads/')
    return render_template(
        'admin_prototype.html',
        name=user_name,
        stream_ready=stream_ready,
        stream_message=stream_message,
        active_video_label=active_video_label,
        using_uploaded_video=using_uploaded_video,
    )


@main.route('/admin-prototype/feed', methods=['GET'])
def admin_prototype_feed():
    try:
        return Response(
            prototype_stream.generate_mjpeg_stream(),
            mimetype='multipart/x-mixed-replace; boundary=frame',
        )
    except RuntimeError as exc:
        return Response(str(exc), status=503, mimetype='text/plain')


@main.route('/admin-prototype/upload', methods=['POST'])
def admin_prototype_upload():
    user_name = request.form.get('user_name', 'Prototype User')
    uploaded_file = request.files.get('video_file')

    if not uploaded_file or uploaded_file.filename == '':
        return redirect(url_for('main.admin_prototype', user_name=user_name))

    prototype_stream.ensure_upload_dir()
    uploaded_file.save(str(prototype_stream.upload_video_path))
    return redirect(url_for('main.admin_prototype', user_name=user_name))

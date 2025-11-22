from flask import jsonify


def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error_code': 'not_found', 'message': str(error)}), 404

    @app.errorhandler(401)
    def unauthorized(error):
        return jsonify({'error_code': 'unauthorized', 'message': str(error)}), 401

    @app.errorhandler(400)
    def bad_request(error):
        return jsonify({'error_code': 'bad_request', 'message': str(error)}), 400

    @app.errorhandler(Exception)
    def generic(error):
        app.logger.error(error)
        return jsonify({'error_code': 'server_error', 'message': 'Unexpected error'}), 500

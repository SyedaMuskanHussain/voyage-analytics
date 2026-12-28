from backend.config import APP_NAME, APP_VERSION, APP_DESCRIPTION


def get_app_info():

    app_info = {
        "name": APP_NAME,
        "version": APP_VERSION,
        "description": APP_DESCRIPTION,
        "status": "Running"
    }

    return app_info
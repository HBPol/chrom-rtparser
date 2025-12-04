class Config:
    UPLOAD_FOLDER = 'app/uploads'
    ALLOWED_EXTENSIONS = {'csv'}
    REQUIRED_HEADERS = {
        'SampleName', 'Retention Time', '% Area', 'Mw',
        'Date Acquired', 'Vial', 'Injection Volume'
    }

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig
}

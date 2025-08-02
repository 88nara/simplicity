from flask import Flask

# Flask 애플리케이션 인스턴스 생성
app = Flask(__name__)

# 기본 라우트 정의
@app.route('/')
def home():
    return "Hello, Flask!"

if __name__ == '__main__':
    # Flask 애플리케이션 실행
    app.run(debug=True)

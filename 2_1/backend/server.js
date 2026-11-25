const app = require('./src/app');
const dotenv = require('dotenv');

// 환경 변수 로드
dotenv.config();

const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
  console.log(`서버가 http://localhost:${PORT} 에서 실행 중입니다.`);
});
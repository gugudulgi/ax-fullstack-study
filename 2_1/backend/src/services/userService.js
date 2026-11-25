const users = [
  { id: 1, name: '홍길동', email: 'hong@example.com' },
  { id: 2, name: '김철수', email: 'kim@example.com' },
];

exports.getAllUsers = () => users;

exports.getUserById = (id) => users.find((u) => u.id === id);
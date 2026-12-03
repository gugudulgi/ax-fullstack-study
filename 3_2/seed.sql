BEGIN;

-- 1) department: +8 (total 10)
INSERT INTO department (dept_name) VALUES
 ('전자공학과'),('기계공학과'),('수학과'),('물리학과'),
 ('경제학과'),('심리학과'),('영어영문학과'),('디자인학과')
ON CONFLICT (dept_name) DO NOTHING;

-- 2) student: +10 (total 12)
INSERT INTO student (student_no, email, name, dept_id)
SELECT v.no, v.email, v.name, d.dept_id
FROM (VALUES
 ('20260003','park@school.ac.kr','박지훈','컴퓨터공학과'),
 ('20260004','choi@school.ac.kr','최유진','경영학과'),
 ('20260005','jung@school.ac.kr','정하늘','전자공학과'),
 ('20260006','kang@school.ac.kr','강도윤','기계공학과'),
 ('20260007','cho@school.ac.kr','조수아','수학과'),
 ('20260008','yoon@school.ac.kr','윤재원','물리학과'),
 ('20260009','jang@school.ac.kr','장예린','경제학과'),
 ('20260010','lim@school.ac.kr','임시우','심리학과'),
 ('20260011','han@school.ac.kr','한지민','영어영문학과'),
 ('20260012','oh@school.ac.kr','오태현','디자인학과')
) AS v(no, email, name, dept)
JOIN department d ON d.dept_name = v.dept
ON CONFLICT DO NOTHING;

-- 3) professor: 10
INSERT INTO professor (name, email, dept_id)
SELECT v.name, v.email, d.dept_id
FROM (VALUES
 ('김교수','prof.kim@school.ac.kr','컴퓨터공학과'),
 ('이교수','prof.lee@school.ac.kr','경영학과'),
 ('박교수','prof.park@school.ac.kr','전자공학과'),
 ('최교수','prof.choi@school.ac.kr','기계공학과'),
 ('정교수','prof.jung@school.ac.kr','수학과'),
 ('강교수','prof.kang@school.ac.kr','물리학과'),
 ('조교수','prof.cho@school.ac.kr','경제학과'),
 ('윤교수','prof.yoon@school.ac.kr','심리학과'),
 ('장교수','prof.jang@school.ac.kr','영어영문학과'),
 ('임교수','prof.lim@school.ac.kr','디자인학과')
) AS v(name, email, dept)
JOIN department d ON d.dept_name = v.dept
ON CONFLICT DO NOTHING;

-- 4) course: 10 (credit 1~4)
INSERT INTO course (title, credit, prof_id)
SELECT v.title, v.credit, p.prof_id
FROM (VALUES
 ('데이터베이스',3,'prof.kim@school.ac.kr'),
 ('마케팅원론',3,'prof.lee@school.ac.kr'),
 ('회로이론',3,'prof.park@school.ac.kr'),
 ('열역학',3,'prof.choi@school.ac.kr'),
 ('선형대수',3,'prof.jung@school.ac.kr'),
 ('일반물리',4,'prof.kang@school.ac.kr'),
 ('미시경제학',3,'prof.cho@school.ac.kr'),
 ('심리학개론',2,'prof.yoon@school.ac.kr'),
 ('영어회화',2,'prof.jang@school.ac.kr'),
 ('UX디자인',1,'prof.lim@school.ac.kr')
) AS v(title, credit, prof_email)
JOIN professor p ON p.email = v.prof_email
WHERE NOT EXISTS (SELECT 1 FROM course c WHERE c.title = v.title);

-- 5) enrollment: 15
INSERT INTO enrollment (student_id, course_id, grade, enrolled_at)
SELECT s.student_id, c.course_id, v.grade, v.at::timestamp
FROM (VALUES
 ('20260001','데이터베이스','A+','2026-03-02 09:00'),
 ('20260001','선형대수','B+','2026-03-02 09:05'),
 ('20260002','마케팅원론','A0','2026-03-02 10:00'),
 ('20260002','미시경제학','B0','2026-03-02 10:10'),
 ('20260003','데이터베이스','A0','2026-03-03 11:00'),
 ('20260004','마케팅원론','C+','2026-03-03 11:30'),
 ('20260005','회로이론','B+','2026-03-03 13:00'),
 ('20260006','열역학',NULL,'2026-03-04 09:00'),
 ('20260007','선형대수','A+','2026-03-04 09:30'),
 ('20260008','일반물리','B0','2026-03-04 14:00'),
 ('20260009','미시경제학','A0','2026-03-05 10:00'),
 ('20260010','심리학개론','B+','2026-03-05 10:30'),
 ('20260011','영어회화',NULL,'2026-03-05 15:00'),
 ('20260012','UX디자인','A0','2026-03-06 09:00'),
 ('20260012','심리학개론','C0','2026-03-06 09:10')
) AS v(no, title, grade, at)
JOIN student s ON s.student_no = v.no
JOIN course c ON c.title = v.title
ON CONFLICT DO NOTHING;

COMMIT;

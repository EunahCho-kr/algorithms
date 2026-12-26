# algorithms

Python으로 푼 백준(BOJ), SWEA, 프로그래머스 문제를 유형별로 모아둔 저장소입니다.

일부 풀이에는 소요 시간과 시도 횟수, 틀렸던 이유를 주석으로 함께 적어두었습니다.

## 유형별 풀이

| 폴더 | 유형 | 내용 | 파일 수 |
| --- | --- | --- | ---: |
| [`bfs`](./bfs) | BFS | 최단 거리, 영역 탐색 | 14 |
| [`dfs_backtracking`](./dfs_backtracking) | DFS · 백트래킹 | 순열·조합, 완전 탐색 | 12 |
| [`dp`](./dp) | DP | 점화식, 배낭 문제 | 14 |
| [`greedy`](./greedy) | 그리디 |  | 7 |
| [`simulation`](./simulation) | 시뮬레이션 | 격자 탐색, 구현력 위주 | 13 |
| [`stack_queue_deque`](./stack_queue_deque) | 스택 · 큐 · 덱 |  | 14 |
| [`linked_list`](./linked_list) | 연결 리스트 |  | 4 |
| [`sort`](./sort) | 정렬 | 정렬 문제, 정렬 알고리즘 직접 구현 | 12 |
| [`recursion`](./recursion) | 재귀 · 분할 정복 |  | 5 |
| [`binary_search`](./binary_search) | 이분 탐색 |  | 1 |
| [`implementation`](./implementation) | 배열 · 문자열 · 구현 |  | 10 |
| [`math`](./math) | 수학 |  | 5 |

[`python_basics`](./python_basics)에는 파이썬 기초 문법과 라이브러리를 연습한 노트북이 있습니다.

## 파일 이름 읽는 법

| 표시 | 출처 |
| --- | --- |
| `_boj` | 백준. 앞의 숫자가 문제 번호 |
| `swea` | SW Expert Academy |
| `pgs` | 프로그래머스 |
| `_draft`, `_modified` | 첫 풀이와 고친 풀이 |

## 같이 보면 좋은 기록

- [토마토 (BOJ 7569)](./bfs/7569_bfs_boj.py): 메모리 초과를 포함한 오답 네 가지와 고친 과정
- [2×n 타일링 (프로그래머스)](./dp/pgs_lv2_tiling.py): 나머지 연산을 매번 해야 빨라지는 이유
- [여행경로 (프로그래머스)](./dfs_backtracking/study_week3.md): 스터디 발표용으로 정리한 접근법

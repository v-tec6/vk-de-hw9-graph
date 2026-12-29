"""Выгрузка результатов ДЗ 3 (MapReduce) из RustFS: частоты пар и троек навыков сегмента Java.

Файлы results/mr/skills_2.csv и skills_3.csv отсортированы по убыванию количества вакансий, при равенстве - по ключу.
Первые 10 строк каждого файла - десять самых частых пар и троек.
"""
import os

import boto3

S3 = boto3.client('s3', endpoint_url=os.environ.get('S3_ENDPOINT', 'http://rustfs:9000'),
                  aws_access_key_id='rustfsadmin', aws_secret_access_key='rustfsadmin', region_name='us-east-1')
for k, name in ((2, 'pairs'), (3, 'triples')):
    body = S3.get_object(Bucket='hh-lake', Key=f'results/mr/skills_{k}.csv')['Body'].read().decode('utf-8')
    with open(f'data/skills_{k}.csv', 'w', encoding='utf-8') as f:
        f.write(body)
    rows = body.strip().split('\n')[1:]
    counts = [int(r.rsplit(',', 1)[1]) for r in rows]
    assert counts == sorted(counts, reverse=True), 'файл не отсортирован по убыванию'
    with open(f'data/top10_{name}.csv', 'w', encoding='utf-8') as f:
        f.write(body.split('\n', 1)[0] + '\n' + '\n'.join(rows[:10]) + '\n')
    print(f'{name}: всего {len(rows)} ключей; топ-10:')
    for i, r in enumerate(rows[:10], 1):
        print(f'  {i:>2}. {r}')
    print(f'  10-е место: {counts[9]} вакансий, 11-е место: {counts[10]}', '(ничья на границе!)' if counts[9] == counts[10] else '')

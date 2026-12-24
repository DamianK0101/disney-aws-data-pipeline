rm -f seed_disney.py && cat << 'EOF' > seed_disney.py
import boto3, random, time
from datetime import datetime, timedelta, timezone

dynamodb = boto3.resource('dynamodb', region_name='eu-central-1')
accounts_tbl = dynamodb.Table('Accounts')
profiles_tbl = dynamodb.Table('Profiles')
sessions_tbl = dynamodb.Table('Sessions')
playback_tbl = dynamodb.Table('PlaybackEvents')
mylist_tbl = dynamodb.Table('MyList')

countries = ['PL', 'US', 'DE', 'UK', 'FR']
statuses = ['ACTIVE', 'ACTIVE', 'ACTIVE', 'PAST_DUE']
ratings = ['7+', '12+', '16+', '18+']
langs = ['pl', 'en', 'de']
avatars = ['mickey_02', 'stitch_01', 'elsa_03', 'vader_01', 'grogu_05']
devices = ['AppleTV-ABCD', 'iPhone-XS-2345', 'SamsungTV-99', 'Chrome-Win11', 'PS5-LivingRoom']
contents = [
    ('MOV#frozen2', 'MOVIE', 6180),
    ('EP#ahsoka_s01e03', 'EPISODE', 2520),
    ('SER#bluey', 'EPISODE', 420),
    ('MOV#insideout2', 'MOVIE', 5760),
    ('SER#mandalorian_s03e01', 'EPISODE', 2100),
    ('MOV#avengers_endgame', 'MOVIE', 10860)
]

def safe_put(table, item):
    while True:
        try:
            table.put_item(Item=item)
            time.sleep(0.15)
            break
        except Exception as e:
            if 'ProvisionedThroughputExceededException' in str(e):
                time.sleep(1.0)
            else:
                raise e

print("1/5 Generowanie 100 kont")
for i in range(1, 101):
    safe_put(accounts_tbl, {
        'AccountID': f"ACC#{1000 + i}",
        'Email': f"user{i}@example.com",
        'FullName': f"User Disney {i}",
        'Country': random.choice(countries),
        'CreatedAt': "2025-01-10T10:00:00Z",
        'Status': random.choice(statuses)
    })

print("2/5 Generowanie 200 profili")
profile_ids = []
for i in range(1, 201):
    prof_id = f"PROF#p{i}"
    acc_id = f"ACC#{1000 + ((i - 1) // 2) + 1}"
    profile_ids.append((prof_id, acc_id))
    safe_put(profiles_tbl, {
        'ProfileID': prof_id,
        'AccountID': acc_id,
        'DisplayName': f"Viewer_{i}",
        'MaturityRating': random.choice(ratings),
        'Language': random.choice(langs),
        'Avatar': random.choice(avatars),
        'KidsMode': (i % 4 == 0)
    })

print("3/5 Generowanie 150 sesji")
now = datetime.now(timezone.utc)
for i in range(1, 151):
    prof_id, acc_id = random.choice(profile_ids)
    safe_put(sessions_tbl, {
        'SessionID': f"SESS#s{1000 + i}",
        'AccountID': acc_id,
        'ProfileID': prof_id,
        'DeviceID': random.choice(devices),
        'IssuedAt': now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        'ExpiresAt': int((now + timedelta(days=30)).timestamp()),
        'IP': f"198.51.100.{random.randint(1, 254)}",
        'Region': 'eu-central-1'
    })

print("4/5 Generowanie 400 zdarzen odtwarzania")
for i in range(1, 401):
    prof_id, acc_id = random.choice(profile_ids)
    cid, ctype, dur = random.choice(contents)
    pos = random.randint(60, dur)
    watched = (now - timedelta(minutes=i * 5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    safe_put(playback_tbl, {
        'ProfileID': prof_id,
        'WatchedAt': watched,
        'AccountID': acc_id,
        'ContentID': cid,
        'ContentType': ctype,
        'PositionSeconds': pos,
        'DurationSeconds': dur,
        'Completed': (pos >= dur * 0.9),
        'DeviceID': random.choice(devices)
    })

print("5/5 Generowanie 200 pozycji ulubionych")
added_pairs = set()
while len(added_pairs) < 200:
    prof_id, _ = random.choice(profile_ids)
    cid, _, _ = random.choice(contents)
    if (prof_id, cid) in added_pairs:
        continue
    added_pairs.add((prof_id, cid))
    ts = (now - timedelta(hours=random.randint(1, 500))).strftime("%Y-%m-%dT%H:%M:%SZ")
    safe_put(mylist_tbl, {
        'ProfileID': prof_id,
        'ContentID': cid,
        'AddedAt': ts,
        'UpdatedAt': ts,
        'Notes': 'Favorite'
    })

print("Zaladowano 1050 rekordow")
EOF
python3 seed_disney.py
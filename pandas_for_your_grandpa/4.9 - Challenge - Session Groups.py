import pandas as pd
import numpy as np

# You run an ecommerce site called shoesfordogs.com.
# You want to analyze your visitors,
# so you compile a DataFrame called hits that represents each time a visitor hit some page on your site.

pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)

generator = np.random.default_rng(90)
products = ['iev','pys','vae','dah','yck','axl','apx','evu','wqv','tfg','aur','rgy','kef','lzj','kiz','oma']
hits = pd.DataFrame({
    'visitor_id': generator.choice(5, size=20, replace=True) + 1,
    'session_id': generator.choice(4, size=20, replace=True),
    'date_time': pd.to_datetime('2020-01-01') + pd.to_timedelta(generator.choice(60, size=20), unit='m'),
    'page_url': [f'shoesfordogs.com/product/{x}' for x in generator.choice(products, size=20, replace=True)]
})
hits['session_id'] = hits.visitor_id * 100 + hits.session_id
print(hits)

# You suspect that the undocumented third-party tracking system on your website is buggy and
# sometimes splits one session into two or more session_ids.
# You want to correct this behavior by creating a field called session_group_id that
# stitches broken session_ids together.

# Two session, A & B, should belong to the same session group if
# a. Their hits overlap in time or
# b. The latest hit from A is within five minutes of the earliest hit from B, or vice-versa

# Associativity applies. So, if A is grouped with B, and B is grouped with C, then A should be grouped with C as well.
# Create a column in hits called session_group_id that identifies which hits belong to the same session group.

# TEACHER'S SOLUTION
# Sort the hits data by visitor_id and date_time
# This isn't necessary but makes the data a little easier to digest and you can see when session breaks occur.
hits.sort_values(by=['visitor_id', 'date_time'], inplace=True)

# Then group by visitor_id and session_id and aggregate them taking the min and max of each date_time.
sessions = hits.groupby(['visitor_id', 'session_id']).agg(
    date_time_min=('date_time', 'min'),
    date_time_max=('date_time', 'max')
)
print(sessions)
#                             date_time_min       date_time_max
# visitor_id session_id
# 1          100        2020-01-01 00:11:00 2020-01-01 00:11:00
#            101        2020-01-01 00:52:00 2020-01-01 00:52:00
#            102        2020-01-01 00:48:00 2020-01-01 00:48:00
# 2          200        2020-01-01 00:16:00 2020-01-01 00:18:00
#            201        2020-01-01 00:40:00 2020-01-01 00:40:00
#            203        2020-01-01 00:37:00 2020-01-01 00:37:00
# 3          300        2020-01-01 00:49:00 2020-01-01 00:49:00
#            302        2020-01-01 00:01:00 2020-01-01 00:54:00
#            303        2020-01-01 00:01:00 2020-01-01 00:01:00
# 4          400        2020-01-01 00:05:00 2020-01-01 00:05:00
#            401        2020-01-01 00:42:00 2020-01-01 00:42:00
#            402        2020-01-01 00:24:00 2020-01-01 00:24:00
#            403        2020-01-01 00:02:00 2020-01-01 00:21:00
# 5          500        2020-01-01 00:39:00 2020-01-01 00:39:00
#            503        2020-01-01 00:31:00 2020-01-01 00:31:00

# Next, sort the sessions by visitor_id and date_time_min
sessions.sort_values(['visitor_id', 'date_time_min'], inplace=True)
print(sessions)
#                           date_time_min       date_time_max
# visitor_id session_id
# 1          100        2020-01-01 00:11:00 2020-01-01 00:11:00
#            102        2020-01-01 00:48:00 2020-01-01 00:48:00
#            101        2020-01-01 00:52:00 2020-01-01 00:52:00
# 2          200        2020-01-01 00:16:00 2020-01-01 00:18:00
#            203        2020-01-01 00:37:00 2020-01-01 00:37:00
#            201        2020-01-01 00:40:00 2020-01-01 00:40:00
# 3          302        2020-01-01 00:01:00 2020-01-01 00:54:00
#            303        2020-01-01 00:01:00 2020-01-01 00:01:00
#            300        2020-01-01 00:49:00 2020-01-01 00:49:00
# 4          403        2020-01-01 00:02:00 2020-01-01 00:21:00
#            400        2020-01-01 00:05:00 2020-01-01 00:05:00
#            402        2020-01-01 00:24:00 2020-01-01 00:24:00
#            401        2020-01-01 00:42:00 2020-01-01 00:42:00
# 5          503        2020-01-01 00:31:00 2020-01-01 00:31:00
#            500        2020-01-01 00:39:00 2020-01-01 00:39:00

# Add 5 minutes to date_time_max
# We can do that with sessions.date_time_max + pd.Timedelta(minutes=5)
# This tells us, if we look at some session that if any subsequent session for the same visitor starts on the before
# this same session, they should be grouped together
sessions['date_time_max_p5'] = sessions.date_time_max + pd.Timedelta(minutes=5)
print(sessions)
#                             date_time_min       date_time_max    date_time_max_p5
# visitor_id session_id
# 1          100        2020-01-01 00:11:00 2020-01-01 00:11:00 2020-01-01 00:16:00
#            102        2020-01-01 00:48:00 2020-01-01 00:48:00 2020-01-01 00:53:00
#            101        2020-01-01 00:52:00 2020-01-01 00:52:00 2020-01-01 00:57:00
# 2          200        2020-01-01 00:16:00 2020-01-01 00:18:00 2020-01-01 00:23:00
#            203        2020-01-01 00:37:00 2020-01-01 00:37:00 2020-01-01 00:42:00
#            201        2020-01-01 00:40:00 2020-01-01 00:40:00 2020-01-01 00:45:00
# 3          302        2020-01-01 00:01:00 2020-01-01 00:54:00 2020-01-01 00:59:00
#            303        2020-01-01 00:01:00 2020-01-01 00:01:00 2020-01-01 00:06:00
#            300        2020-01-01 00:49:00 2020-01-01 00:49:00 2020-01-01 00:54:00
# 4          403        2020-01-01 00:02:00 2020-01-01 00:21:00 2020-01-01 00:26:00
#            400        2020-01-01 00:05:00 2020-01-01 00:05:00 2020-01-01 00:10:00
#            402        2020-01-01 00:24:00 2020-01-01 00:24:00 2020-01-01 00:29:00
#            401        2020-01-01 00:42:00 2020-01-01 00:42:00 2020-01-01 00:47:00
# 5          503        2020-01-01 00:31:00 2020-01-01 00:31:00 2020-01-01 00:36:00
#            500        2020-01-01 00:39:00 2020-01-01 00:39:00 2020-01-01 00:44:00
# For example, let's look at session 403:
# # 4          403        2020-01-01 00:02:00 2020-01-01 00:21:00 2020-01-01 00:26:00
# The first one started by user 4, the session ended at 00:21:00
# So any subsequent session for visitor 4 that started on or before 00:26:00 (5 minutes after the session ended)
# should be grouped with session 403; so it means both sessions 400 (00:05:00) and 402 (00:24:00) should get grouped
# with 403.

# In order to create a link between these, we can take a cumulative max of date_time_max_p5
sessions['date_time_max_p5_cummax'] = sessions.groupby('visitor_id')['date_time_max_p5'].cummax()
print(sessions)
#                             date_time_min       date_time_max    date_time_max_p5 date_time_max_p5_cummax
# visitor_id session_id
# 1          100        2020-01-01 00:11:00 2020-01-01 00:11:00 2020-01-01 00:16:00     2020-01-01 00:16:00
#            102        2020-01-01 00:48:00 2020-01-01 00:48:00 2020-01-01 00:53:00     2020-01-01 00:53:00
#            101        2020-01-01 00:52:00 2020-01-01 00:52:00 2020-01-01 00:57:00     2020-01-01 00:57:00
# 2          200        2020-01-01 00:16:00 2020-01-01 00:18:00 2020-01-01 00:23:00     2020-01-01 00:23:00
#            203        2020-01-01 00:37:00 2020-01-01 00:37:00 2020-01-01 00:42:00     2020-01-01 00:42:00
#            201        2020-01-01 00:40:00 2020-01-01 00:40:00 2020-01-01 00:45:00     2020-01-01 00:45:00
# 3          302        2020-01-01 00:01:00 2020-01-01 00:54:00 2020-01-01 00:59:00     2020-01-01 00:59:00
#            303        2020-01-01 00:01:00 2020-01-01 00:01:00 2020-01-01 00:06:00     2020-01-01 00:59:00
#            300        2020-01-01 00:49:00 2020-01-01 00:49:00 2020-01-01 00:54:00     2020-01-01 00:59:00
# 4          403        2020-01-01 00:02:00 2020-01-01 00:21:00 2020-01-01 00:26:00     2020-01-01 00:26:00
#            400        2020-01-01 00:05:00 2020-01-01 00:05:00 2020-01-01 00:10:00     2020-01-01 00:26:00
#            402        2020-01-01 00:24:00 2020-01-01 00:24:00 2020-01-01 00:29:00     2020-01-01 00:29:00
#            401        2020-01-01 00:42:00 2020-01-01 00:42:00 2020-01-01 00:47:00     2020-01-01 00:47:00
# 5          503        2020-01-01 00:31:00 2020-01-01 00:31:00 2020-01-01 00:36:00     2020-01-01 00:36:00
#            500        2020-01-01 00:39:00 2020-01-01 00:39:00 2020-01-01 00:44:00     2020-01-01 00:44:00

# So we stil haven't linked session 400 and session 402
# To do that, we need to get the previous date_time_max_p5_cummax with each visitor_id, which we can do like this:
sessions['date_time_max_p5_cummax_prev'] = sessions.groupby('visitor_id')['date_time_max_p5_cummax'].transform(pd.Series.shift)
print(sessions)
#                            date_time_min       date_time_max    date_time_max_p5 date_time_max_p5_cummax date_time_max_p5_cummax_prev
# visitor_id session_id
# 1          100        2020-01-01 00:11:00 2020-01-01 00:11:00 2020-01-01 00:16:00     2020-01-01 00:16:00                          NaT
#            102        2020-01-01 00:48:00 2020-01-01 00:48:00 2020-01-01 00:53:00     2020-01-01 00:53:00          2020-01-01 00:16:00
#            101        2020-01-01 00:52:00 2020-01-01 00:52:00 2020-01-01 00:57:00     2020-01-01 00:57:00          2020-01-01 00:53:00
# 2          200        2020-01-01 00:16:00 2020-01-01 00:18:00 2020-01-01 00:23:00     2020-01-01 00:23:00                          NaT
#            203        2020-01-01 00:37:00 2020-01-01 00:37:00 2020-01-01 00:42:00     2020-01-01 00:42:00          2020-01-01 00:23:00
#            201        2020-01-01 00:40:00 2020-01-01 00:40:00 2020-01-01 00:45:00     2020-01-01 00:45:00          2020-01-01 00:42:00
# 3          302        2020-01-01 00:01:00 2020-01-01 00:54:00 2020-01-01 00:59:00     2020-01-01 00:59:00                          NaT
#            303        2020-01-01 00:01:00 2020-01-01 00:01:00 2020-01-01 00:06:00     2020-01-01 00:59:00          2020-01-01 00:59:00
#            300        2020-01-01 00:49:00 2020-01-01 00:49:00 2020-01-01 00:54:00     2020-01-01 00:59:00          2020-01-01 00:59:00
# 4          403        2020-01-01 00:02:00 2020-01-01 00:21:00 2020-01-01 00:26:00     2020-01-01 00:26:00                          NaT
#            400        2020-01-01 00:05:00 2020-01-01 00:05:00 2020-01-01 00:10:00     2020-01-01 00:26:00          2020-01-01 00:26:00
#            402        2020-01-01 00:24:00 2020-01-01 00:24:00 2020-01-01 00:29:00     2020-01-01 00:29:00          2020-01-01 00:26:00
#            401        2020-01-01 00:42:00 2020-01-01 00:42:00 2020-01-01 00:47:00     2020-01-01 00:47:00          2020-01-01 00:29:00
# 5          503        2020-01-01 00:31:00 2020-01-01 00:31:00 2020-01-01 00:36:00     2020-01-01 00:36:00                          NaT
#            500        2020-01-01 00:39:00 2020-01-01 00:39:00 2020-01-01 00:44:00     2020-01-01 00:44:00          2020-01-01 00:36:00

# Then, we check if each session should be grouped with one in the previous row by checking if the date_time_min is
# less than or equal to sessions.date_time_max_p5_cummax_prev
sessions['group_with_prev'] = sessions.date_time_min <= sessions.date_time_max_p5_cummax_prev
print(sessions)
#                             date_time_min       date_time_max    date_time_max_p5 date_time_max_p5_cummax date_time_max_p5_cummax_prev  group_with_prev
# visitor_id session_id
# 1          100        2020-01-01 00:11:00 2020-01-01 00:11:00 2020-01-01 00:16:00     2020-01-01 00:16:00                          NaT            False
#            102        2020-01-01 00:48:00 2020-01-01 00:48:00 2020-01-01 00:53:00     2020-01-01 00:53:00          2020-01-01 00:16:00            False
#            101        2020-01-01 00:52:00 2020-01-01 00:52:00 2020-01-01 00:57:00     2020-01-01 00:57:00          2020-01-01 00:53:00             True
# 2          200        2020-01-01 00:16:00 2020-01-01 00:18:00 2020-01-01 00:23:00     2020-01-01 00:23:00                          NaT            False
#            203        2020-01-01 00:37:00 2020-01-01 00:37:00 2020-01-01 00:42:00     2020-01-01 00:42:00          2020-01-01 00:23:00            False
#            201        2020-01-01 00:40:00 2020-01-01 00:40:00 2020-01-01 00:45:00     2020-01-01 00:45:00          2020-01-01 00:42:00             True
# 3          302        2020-01-01 00:01:00 2020-01-01 00:54:00 2020-01-01 00:59:00     2020-01-01 00:59:00                          NaT            False
#            303        2020-01-01 00:01:00 2020-01-01 00:01:00 2020-01-01 00:06:00     2020-01-01 00:59:00          2020-01-01 00:59:00             True
#            300        2020-01-01 00:49:00 2020-01-01 00:49:00 2020-01-01 00:54:00     2020-01-01 00:59:00          2020-01-01 00:59:00             True
# 4          403        2020-01-01 00:02:00 2020-01-01 00:21:00 2020-01-01 00:26:00     2020-01-01 00:26:00                          NaT            False
#            400        2020-01-01 00:05:00 2020-01-01 00:05:00 2020-01-01 00:10:00     2020-01-01 00:26:00          2020-01-01 00:26:00             True
#            402        2020-01-01 00:24:00 2020-01-01 00:24:00 2020-01-01 00:29:00     2020-01-01 00:29:00          2020-01-01 00:26:00             True
#            401        2020-01-01 00:42:00 2020-01-01 00:42:00 2020-01-01 00:47:00     2020-01-01 00:47:00          2020-01-01 00:29:00            False
# 5          503        2020-01-01 00:31:00 2020-01-01 00:31:00 2020-01-01 00:36:00     2020-01-01 00:36:00                          NaT            False
#            500        2020-01-01 00:39:00 2020-01-01 00:39:00 2020-01-01 00:44:00     2020-01-01 00:44:00          2020-01-01 00:36:00            False

# Now, whenever we see a True value, we want to assign that record the same id as the one before it
# and when we see a False value, we should create a new id
# A trick to do this is to negate these boolean values and take their cumulative sum
# Remember, False is zero and True is one, so it's like taking a cumulative sum of zeroes and ones
sessions['sessions_group_id'] = (~sessions.group_with_prev).cumsum()
print(sessions)

# The last step is to insert the sessions_group_id back into the hits table, which we can do with a simple inner join.
hits = pd.merge(left=hits, right=sessions[['sessions_group_id']], on='session_id')
print(hits)
#     visitor_id  session_id           date_time                      page_url  sessions_group_id
# 0            1         100 2020-01-01 00:11:00  shoesfordogs.com/product/apx                  1
# 1            1         102 2020-01-01 00:48:00  shoesfordogs.com/product/evu                  2
# 2            1         101 2020-01-01 00:52:00  shoesfordogs.com/product/iev                  2
# 3            2         200 2020-01-01 00:16:00  shoesfordogs.com/product/aur                  3
# 4            2         200 2020-01-01 00:18:00  shoesfordogs.com/product/oma                  3
# 5            2         203 2020-01-01 00:37:00  shoesfordogs.com/product/rgy                  4
# 6            2         201 2020-01-01 00:40:00  shoesfordogs.com/product/yck                  4
# 7            3         302 2020-01-01 00:01:00  shoesfordogs.com/product/dah                  5
# 8            3         302 2020-01-01 00:33:00  shoesfordogs.com/product/pys                  5
# 9            3         302 2020-01-01 00:48:00  shoesfordogs.com/product/kef                  5
# 10           3         302 2020-01-01 00:54:00  shoesfordogs.com/product/tfg                  5
# 11           3         303 2020-01-01 00:01:00  shoesfordogs.com/product/lzj                  5
# 12           3         300 2020-01-01 00:49:00  shoesfordogs.com/product/kef                  5
# 13           4         403 2020-01-01 00:02:00  shoesfordogs.com/product/lzj                  6
# 14           4         403 2020-01-01 00:21:00  shoesfordogs.com/product/oma                  6
# 15           4         400 2020-01-01 00:05:00  shoesfordogs.com/product/pys                  6
# 16           4         402 2020-01-01 00:24:00  shoesfordogs.com/product/apx                  6
# 17           4         401 2020-01-01 00:42:00  shoesfordogs.com/product/evu                  7
# 18           5         503 2020-01-01 00:31:00  shoesfordogs.com/product/dah                  8
# 19           5         500 2020-01-01 00:39:00  shoesfordogs.com/product/apx                  9

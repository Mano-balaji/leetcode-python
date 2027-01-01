SELECT 
    user_id,
    count(follower_id) as followers_count
FROM Followers as f 
GROUP BY user_id 
ORDER BY user_id asc;

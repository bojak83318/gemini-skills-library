import sys
import json
import time
import os
from pathlib import Path
from curl_cffi import requests
from markdownify import markdownify as md

TOPICS = [
    {"id": "246817", "slug": "persona-kappa"},
    {"id": "224086", "slug": "benchmarking-ai-box"},
    {"id": "233133", "slug": "vllm-api-install-fails"},
    {"id": "235174", "slug": "best-platform-ai-ml"},
    {"id": "247625", "slug": "hybrid-inference"}
]

def extract_topic(topic_info, session):
    topic_id = topic_info["id"]
    base_url = f"https://forum.level1techs.com/t/{topic_id}"
    json_url = f"{base_url}.json"
    print(f"Fetching: {json_url}")
    
    response = session.get(json_url)
    if response.status_code != 200:
        print(f"Error {response.status_code} for {topic_id}")
        return None

    data = response.json()
    post_stream = data.get("post_stream", {})
    post_ids = post_stream.get("stream", [])
    
    # Just get the first chunk (up to 20 posts) for brevity if needed, 
    # but let's try to get all posts if it's not too many.
    # The b70 script took 126 posts.
    target_ids = post_ids[:50] 
    
    all_posts = []
    for i in range(0, len(target_ids), 20):
        chunk_ids = target_ids[i:i+20]
        ids_str = "&post_ids[]=".join(map(str, chunk_ids))
        chunk_url = f"https://forum.level1techs.com/t/{topic_id}/posts.json?post_ids[]={ids_str}"
        chunk_resp = session.get(chunk_url)
        if chunk_resp.status_code == 200:
            all_posts.extend(chunk_resp.json().get("post_stream", {}).get("posts", []))
        time.sleep(0.5)

    mappings = []
    for post in all_posts:
        content_md = md(post.get("cooked", ""), strip=["img", "video"])
        mappings.append({
            "username": post.get("username"),
            "post_number": post.get("post_number"),
            "created_at": post.get("created_at"),
            "board": "Level1Techs Forum",
            "topic": data.get("title"),
            "post_id": post.get("id"),
            "content_markdown": content_md.strip(),
            "reply_to_post_number": post.get("reply_to_post_number")
        })

    primitive = {
        "primitive_id": f"{topic_info['slug']}-primitive",
        "version": "1.0.0",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": base_url,
        "data": {
            "domain": "forum.level1techs.com",
            "topic_id": topic_id,
            "topic_title": data.get("title"),
            "category_id": data.get("category_id"),
            "mappings": mappings
        }
    }
    return primitive

def main():
    s = requests.Session(impersonate="chrome124")
    results = []
    for t in TOPICS:
        p = extract_topic(t, s)
        if p:
            results.append(p)
            # Save individual file
            filename = f"{t['slug']}-primitive.json"
            with open(filename, 'w') as f:
                json.dump(p, f, indent=2)
            print(f"✓ Saved {filename}")
        time.sleep(2)

if __name__ == "__main__":
    main()

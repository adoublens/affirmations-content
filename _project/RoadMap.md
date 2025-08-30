# Affirmations Content Compiler

I want to extract CSV content and YouTube videos. The content will need to be formatted into JSON files in a specific structure.

## YouTube Content Compiler

I want to create a Python script that will help me to extract content from YouTube videos that I want to include an in affirmations app.

The script should ask for:
- the URL to a public playlist which contains all of the videos I want to capture information about
- all of the videos in the playlist should be processed automatically
-  the category the videos in the playlist belongs to:
    - affirmations
    - bible
    - yoga
    - meditation
    - artsy-creative

Once this information is provided then I want the python script to extract content (see details below).

### Extracting Content from the YouTube video

The content I will need to extract from the playlist is:
- the theme (restorative, peaceful, energetic) - it will be included in the playlist name, such as
    - yoga - restorative
    - yoga - peaceful
    - yoga - energetic
- you can extract the terms `restorative`, `peaceful` and `energetic` from the playlist title and use that for the theme

The content I will need to extract from these videos include
- the video ID
- the video title
- the URL for the video
- the creator/channel name
- the creator/channel URL
- a thumbnail image of the video
- an alt tag for the video
- tags related to the video

The videos content should be added to a single JSON file called `youtube-videos.json`

Each time the script is called, it should append new content to the end of the existing json file.

If a video appears in more than one playlist (e.g. the same video ID appears in `yoga - restorative` and `yoga - peaceful`) then do not add the video twice, just update the existing property `themes` array to include that additional theme (e.g. `"themes": ["restorative", "peaceful"]`).

If you're not sure you can stop the script from running to ask me a yes/no question and then continue to run the script based on my response.

### JSON format

Below is an example of the JSON file and format the data should be transformed into:

(`youtube-videos.json`)
```json
{
"videos": [
    {
      "id": "ZgHo2xL3vX0",
      "title": "Powerful Positive Morning Affirmations ☀️ start your day w/ bright beautiful energy",
      "url": "https://www.youtube.com/watch?v=uT6ASPy2Dbs",
      "creator": "Lavendaire",
      "creatorChannel": "https://www.youtube.com/@Lavendaire",
      "category": "affirmations",
      "themes": ["restorative", "peaceful"],
      "thumbnail": {
        "filename": "lavendaire-morning-affirmations.jpg",
        "alt": "Morning affirmations video thumbnail"
      },
      "tags": ["morning", "affirmations", "positive", "energy"],
      "active": true
    },
 ]
}    
```

Create a sub-folder called `videos` to store the `youtube-videos.json` file. 


## CSV Content Compiler

I want to create a completely separate Python script that will help me to extract content from a CSV `output_AFFIRMATIONS.CSV`.

### Extracting Content from the CSV

The content I will need to extract from the playlist are:
- text
- category

All other fields in the JSON file example can be left blank.

### CSV Data Example

Below is an example of entries within the CSV file

``
49,0,"I fully approve of who I am, even as I get better.",,49,1,Positive Thinking,,49,
50,0,My mind is free and open to everything,,50,1,Creativity,8,50,
51,0,I have endless creativity,,51,1,Creativity,10,51,
52,0,Creative ideas just flow out of my mind naturally,,52,1,Creativity,19,52,
53,0,I am effortlessly creative at all times,,53,1,Creativity,,53,
10,0,I feel healthy and more energetic every day. ,,10,1,Health,,10,
11,0,I am becoming more healthier each and every passing minute. ,,11,1,Health,,11,
12,0,I am patient with my mind and my body.,,12,1,Health,,12,
13,0,I am confident that my body can heal complety.,,13,1,Health,,13,
``

Based on the CSV the fields would be mapped as follows
- Column 1 (index 0): ID number (49, 50, 51, etc.)
- Column 3 (index 2): Affirmation text (quoted)
- Column 7 (index 6): Category (Positive Thinking, Creativity, Health)


### JSON format

Below is an example of the JSON file and format the data should be transformed into.

Some additional formatting notes:
- Convert the 'category' property to lowercase.

(`affirmations.json`)
```json
{
  "affirmations": [
    {
      "id": "11",
      "text": "I am becoming more healthier each and every passing minute.",
      "author": "",
      "category": "health",
      "themes": [],
      "tags": [],
      "image": {
        "filename": "",
        "alt": ""
      },
      "active": true
    },
  ]
}
  ```

  Create a sub-folder called `affirmations` to store the `affirmations.json` file.


  
import requests
import time

##API AND FILE SETUP 
base_url = "https://api.assemblyai.com/v2/transcript"
headers = {"authorization": ""}

audio_file = "https://drive.google.com/"


#to-do: customaisable paramaters 
def submit(job_data):
    r = requests.post(base_url, headers=headers, json=job_data)
    if r.status_code != 200:
        r.raise_for_status()
    return r.json()["id"] # return job-id 
    

def poll(job_id: str) -> dict:
    url = f"{base_url}/{job_id}"
    while True:
        data = requests.get(url, headers=headers, timeout=30)
        #data.raise_for_status()
        transcript = data.json()
        
        if transcript["status"] == "completed":
            return transcript
        elif transcript["status"] == "error":
            raise RuntimeError(f"Transcription failed: {transcript.get('error')}")
        time.sleep(3)

summarisation_job = {
    "audio_url": audio_file,
    "summarization": True,
    "summary_model": "informative",
    "summary_type": "bullets"
}

def main():
    transcript_summary_id = submit(job_data=summarisation_job)
    poll_request = poll(job_id=transcript_summary_id)

    print(poll_request["text"])
    #transcript = poll(job_id=) # print(transcript["text"])


if __name__ == "__main__":
    main()

##setting up jobs - running multiple at the same time 
##combining the results of the jobs? 

##running on multiple audio files

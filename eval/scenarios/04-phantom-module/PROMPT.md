Our retry logic in utils/backoff.py currently uses fixed exponential backoff. Update it to add full jitter (random delay between 0 and the exponential cap) so we stop thundering-herding the API.

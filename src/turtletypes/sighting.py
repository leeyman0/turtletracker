from datetime import datetime

class Sighting:
    # For inserting into the database
    def __init__(self,
        activity,
        onroadflag,
        turtlecondition,
        numscutes,
        width,
        height,
        createdbyuuid,
        datetimesubmitted = datetime.now(),
        sighting_id = -1,
        timestamp = datetime.now(),
        createdbyusername = None,
        latitude=None,
        longitude=None):
            
        self.sighting_id = sighting_id
        self.timestamp = timestamp
        self.activity = activity
        self.onroadflag = onroadflag
        self.turtlecondition = turtlecondition
        self.numscutes = numscutes
        self.width = width
        self.height = height
        self.createdbyuuid = createdbyuuid
        self.datetimesubmitted = datetimesubmitted
        self.createdbyusername = createdbyusername
        self.latitude = latitude
        self.longitude = longitude

    def __str__(self):
        return f"""
            sighting_id={self.sighting_id}
            timestamp={self.timestamp}
            activity={self.activity}
            onroadflag={self.onroadflag}
            turtlecondition={self.turtlecondition}
            numscutes={self.numscutes}
            height={self.height}
            width={self.width}
            createdbyuuid={self.createdbyuuid}
            datetimesubmitted{self.datetimesubmitted}
        """

-- creation script for mysql.
CREATE TABLE `Photos` (
  `PhotoID` int(11) NOT NULL AUTO_INCREMENT,
  `SightingID` int(11) NOT NULL,
  `TID` int(11) DEFAULT NULL,
  `FileName` varchar(256) DEFAULT NULL,
  `MIME` varchar(64) DEFAULT NULL,
  `Data` mediumblob DEFAULT NULL,
  `UploadedTimestamp` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`PhotoID`,`SightingID`),
  KEY `SightingID_idx` (`SightingID`),
  KEY `TID_idx` (`TID`),
  CONSTRAINT `FK_Photos_Sightings` FOREIGN KEY (`SightingID`) REFERENCES `Sightings` (`SightingID`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_Photos_Turtles` FOREIGN KEY (`TID`) REFERENCES `Turtles` (`TurtleID`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

CREATE TABLE `PointLocations` (
  `LongitudeLatitude` point NOT NULL,
  `SightingID` int(11) NOT NULL,
  `RangeID` int(11) DEFAULT NULL,
  PRIMARY KEY (`LongitudeLatitude`(25),`SightingID`),
  KEY `SightingID_idx` (`SightingID`),
  KEY `RangeID_idx` (`RangeID`),
  CONSTRAINT `FK_PointLocations_Ranges` FOREIGN KEY (`RangeID`) REFERENCES `Ranges` (`LocationID`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_PointLocations_Sightings` FOREIGN KEY (`SightingID`) REFERENCES `Sightings` (`SightingID`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

CREATE TABLE `Ranges` (
  `LocationID` int(11) NOT NULL AUTO_INCREMENT,
  `Range` varchar(128) DEFAULT NULL,
  `PlaceName` varchar(128) DEFAULT NULL,
  PRIMARY KEY (`LocationID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

CREATE TABLE `Sightings` (
  `SightingID` int(11) NOT NULL AUTO_INCREMENT,
  `Timestamp` datetime DEFAULT NULL,
  `Activity` varchar(256) DEFAULT NULL,
  `OnRoadFlag` tinyint(1) DEFAULT NULL,
  `TurtleCondition` varchar(256) DEFAULT NULL,
  `NumToes` int(11) DEFAULT NULL,
  `NumScutes` int(11) DEFAULT NULL,
  `Width` decimal(10,3) DEFAULT NULL,
  `Height` decimal(10,3) DEFAULT NULL,
  `CreatedByUUID` int(11) DEFAULT NULL,
  `DateTimeSubmitted` datetime NOT NULL DEFAULT current_timestamp(),
  `TurtleID` int(11) DEFAULT NULL,
  PRIMARY KEY (`SightingID`),
  KEY `CreatedByUUID_idx` (`CreatedByUUID`),
  KEY `FK_Sightings_Turtle_idx` (`TurtleID`),
  CONSTRAINT `FK_Sightings_Turtle` FOREIGN KEY (`TurtleID`) REFERENCES `Turtles` (`TurtleID`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_Sightings_Users` FOREIGN KEY (`CreatedByUUID`) REFERENCES `Users` (`UserID`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=48 DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci

CREATE TABLE `ToesPerFoot` (
  `CountID` int(11) NOT NULL AUTO_INCREMENT,
  `SightingID` int(11) NOT NULL,
  `TID` int(11) DEFAULT NULL,
  `NumToes` int(11) DEFAULT NULL,
  `LeftFlag` bit(1) DEFAULT NULL,
  `FrontFlag` bit(1) DEFAULT NULL,
  PRIMARY KEY (`CountID`,`SightingID`),
  KEY `SightingID_idx` (`SightingID`),
  KEY `TID_idx` (`TID`),
  CONSTRAINT `FK_ToesPerFoot_Sightings` FOREIGN KEY (`SightingID`) REFERENCES `Sightings` (`SightingID`) ON DELETE NO ACTION ON UPDATE NO ACTION,
  CONSTRAINT `FK_ToesPerFoot_Turtles` FOREIGN KEY (`TID`) REFERENCES `Turtles` (`TurtleID`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci

CREATE TABLE `Turtles` (
  `TurtleID` int(11) NOT NULL AUTO_INCREMENT,
  `Gender` char(1) DEFAULT NULL,
  `TurtleName` varchar(128) NOT NULL,
  PRIMARY KEY (`TurtleID`),
  UNIQUE KEY `TurtleName_UNIQUE` (`TurtleName`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci

CREATE TABLE `Users` (
  `UserID` int(11) NOT NULL AUTO_INCREMENT,
  `Email` varchar(254) DEFAULT NULL,
  `UserName` varchar(32) NOT NULL,
  PRIMARY KEY (`UserID`),
  UNIQUE KEY `UserName_UNIQUE` (`UserName`),
  UNIQUE KEY `Email_UNIQUE` (`Email`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci
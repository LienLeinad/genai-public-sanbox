# Create your Pydantic Models here.
# NOTE: These will not create database migrations
from datetime import date
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Gender(str, Enum):
    GENDER_NOT_SPECIFIED = "Gender Not Specified"
    GENDER_MALE = "Male"
    GENDER_FEMALE = "Female"


class MaritalStatus(str, Enum):
    SINGLE = "Single"
    MARRIED = "Married"
    SEPARATED = "Separated"
    WIDOWED = "Widowed"
    MARITAL_STATUS_NOT_SPECIFIED = "Marital Status Not Specified"


class ValidIdFileType(str, Enum):
    COLLEGE_ID = "College ID"
    PASSPORT = "Passport"
    DRIVERS_LICENSE = "Driver's License"
    STUDENT_PERMIT = "Student Permit with Official Receipt"
    UMID = "UMID (Unified Multi-Purpose Identification)"
    AFP_ID = "Armed Forces of the Philippines ID"
    BARANGAY_ID = "Barangay ID"
    BFP_ID = "Bureau of Fire Protection ID"
    DSWD_CERT = "Department of Social Welfare and Development Certification"
    GSIS_ECARD = "Government Service Insurance System e-Card"
    NATIONAL_ID = "National ID"
    NBI_CLEARANCE = "National Bureau of Investigation (NBI) Clearance"
    NCWDP_CERT = "Certification from the National Council for the Welfare of Disabled Persons (NCWDP)"
    INTEGRATED_BAR_ID = "National Integrated Bar of the Philippines ID"
    OTHER_PHOTO_ID = "Other Photo IDs"
    PHILHEALTH_ID = "Philhealth ID"
    PNP_ID = "Philippine National Police ID"
    POLICE_CLEARANCE = "Police Clearance Certificate or Card"
    POSTAL_ID = "Postal ID"
    PRC_ID = "Professional Regulation Commission (PRC) ID"
    SEAMANS_BOOK = "Seaman's Books"
    SSS_CARD = "Social Security System Card"
    TIN_ID = "Taxpayer Identification Number (TIN) ID"
    VOTERS_CERTIFICATE = "Voter's Certificate"
    VOTERS_ID = "Voter's ID"


class ValidIdFileModel(BaseModel):
    first_name: Optional[str] = Field(
        ..., description="First name of the issuant of the file"
    )
    last_name: Optional[str] = Field(
        ..., description="Last name of the issuant of the file"
    )
    expiration_date: Optional[date] = Field(
        ..., description="Date when the ID in the image expires"
    )
    address_line_1: Optional[str] = Field(
        ...,
        description="Permanent or Living Address of the issuant of the file, do not confuse with the address of the business or the name of the employer",
    )
    student_id_number: Optional[str] = Field(
        ...,
        description="Student ID number of the issuant of the file. This is not to be confused with other ID Numbers like the TIN or SSS number or file numbers. This is the ID number that is assigned to the student by the school or university. Typically this is prefixed by words like 'Student ID' or 'Student No.' or 'ID No.'",
    )
    degree: Optional[str] = Field(
        ...,
        description="Academic degree of the issuant of the file.",
    )
    program: Optional[str] = Field(
        ...,
        description="Academic Program of the issuant of the file.",
    )
    valid_id_file_type: Optional[ValidIdFileType] = Field(
        ..., description="Type of valid ID file"
    )
    date_of_birth: Optional[date] = Field(
        ...,
        description="Date of birth of the owner of the id. This is typically prefixed by either the word Date of Birth or Birthdate in the file.",
    )
    place_of_birth: Optional[str] = Field(
        ...,
        description="Place of birth of the owner of the id. This is typically prefixed by either the word Place of Birth or Birthplace in the file.",
    )
    valid_id_number: Optional[str] = Field(
        ...,
        description="Id Number as written in the file. This is typically prefixed by either the word ID Number or ID No. or Passport No. in the file. Only find for this in these fields, do not confuse valid id number with any other stray text in the image",
    )
    nationality: Optional[str] = Field(
        ...,
        description="Nationality of the owner of the id. This is typically Filipino if the ID file type is from the Philippines.",
    )
    gender: Optional[Gender] = Field(
        ...,
        description="Gender of the owner of the id. This is typically prefixed by either the word Sex or Gender in the file.",
    )
    sss_number: Optional[str] = Field(
        ...,
        description="Social Security Number of the owner of the id. This is typically prefixed by either the word SSS Number or SSS in the file.",
    )
    tin_number: Optional[str] = Field(
        ...,
        description="Tax Identification Number of the owner of the id. This is typically prefixed by either the word TIN Number or TIN in the file.",
    )
    marital_status: Optional[MaritalStatus] = Field(
        ...,
        description="Marital Status of the owner of the id. This is typically prefixed by either the word Marital Status or Civil Status in the file.",
    )

    issuing_authority: Optional[str] = Field(
        ...,
        description="Issuing body of the valid id file, this is usually under or beside the words 'Issuing Authority' or similar.",
    )

    date_issued: Optional[str] = Field(
        ...,
        description="The date when the valid id file was issued, this is usually beside or under the words 'date issued', 'date of issue', or similar.",
    )

    weight: Optional[str] = Field(
        ...,
        description="Weight of the issuant of the file. This is usually seen next to 'weight' in the file",
    )

valid_id_file_guidelines = """
    1. Valid ID File Types
    The following are the recognized types of ID files that can be classified as valid:

        - College ID
        - Passport
        - Driver's License or Student Permit with Official Receipt
        - UMID (Unified Multi-Purpose Identification)
        - Armed Forces of the Philippines ID
        - Barangay ID
        - Bureau of Fire Protection ID
        - Department of Social Welfare and Development Certification
        - Government Service Insurance System e-Card
        - National ID
        - National Bureau of Investigation (NBI) Clearance
        - Certification from the National Council for the Welfare of Disabled Persons (NCWDP)
        - National Integrated Bar of the Philippines ID
        - Other Photo IDs
        - Philhealth ID
        - Philippine National Police ID
        - Police Clearance Certificate or Card
        - Postal ID
        - Professional Regulation Commission (PRC) ID
        - Seaman's Books
        - Social Security System Card
        - Taxpayer Identification Number (TIN) ID
        - Voter's Certificate
        - Voter's ID

    2. Photo Quality and Visibility
        - Clarity: The photo of the ID must be clear and visible.
        - Completeness: There should not be any cropped parts of the ID.
        - Case-Free: The ID must not be enclosed in any case.
    3. The ID must not be expired based on the current date set in {datetime}.
    4. A Person's name should clearly be shown in the image.
        4.1. If any details of their name is obscured or not visible, then The document is not valid.
        4.2. Look for the first and last name of the owner of the valid id file. If these are not present or not readable, then the document is not valid
    5. If the ID has a picture of the owner. The picture must show an actual human face
        5.1 If the photo is not human, or is detected to be a cartoon, animated, or the like, then it is not valid.
"""

from typing import Optional

from pydantic import BaseModel, Field


class Agreement(BaseModel):
    agreement_value: Optional[int] = Field(
        description=(
            "The agreement's rent amount in rupees, not a deposit, advance, or total "
            "of several amounts. Return only the integer amount with no currency "
            "symbol, commas, decimal places, or text. Return null if no agreement "
            "rent amount is stated."
        ),
    )
    start_date: Optional[str] = Field(
        description=(
            "The date when the agreement takes effect, not merely the signing date. "
            "Return it exactly as DD.MM.YYYY, for example 20.05.2007. If only a "
            "duration is stated, return null rather than inventing a date."
        ),
    )
    end_date: Optional[str] = Field(
        description=(
            "The date when the agreement expires, in DD.MM.YYYY format. If the "
            "document gives only a duration (for example, 11 months from the start "
            "date), calculate the end date from the start date and return the result "
            "in DD.MM.YYYY format; return null if neither a date nor a calculable "
            "duration is present."
        ),
    )
    renewal_notice: Optional[int] = Field(
        description=(
            "The notice period required for renewal, expressed as an integer number "
            "of days. Convert notice periods stated in months to days. Do not confuse "
            "renewal notice with a separate termination notice. Return null if no "
            "renewal notice is stated."
        ),
    )
    party_one: Optional[str] = Field(
        description=(
            "The name of the first party as it appears in the agreement, normally "
            "the lessor or owner. Preserve the name's exact spelling and punctuation, "
            "and any title that is explicitly written (for example, MR.); do not add "
            "a title or include an address."
        ),
    )
    party_two: Optional[str] = Field(
        description=(
            "The name of the second party as it appears in the agreement, normally "
            "the lessee or tenant. Preserve the name's exact spelling and punctuation, "
            "and any title that is explicitly written; do not add a title or include "
            "an address."
        ),
    )


if __name__ == "__main__":
    sample = Agreement(
        agreement_value=6500,
        start_date="20.05.2007",
        end_date="20.05.2008",
        renewal_notice=15,
        party_one="Antonio Levy S. Ingles, Jr. and/or Mary Rose C. Ingles",
        party_two="GERALDINE Q. GALINATO",
    )
    print(sample)

    empty = Agreement(
        agreement_value=None,
        start_date=None,
        end_date=None,
        renewal_notice=None,
        party_one=None,
        party_two=None,
    )
    print(empty)

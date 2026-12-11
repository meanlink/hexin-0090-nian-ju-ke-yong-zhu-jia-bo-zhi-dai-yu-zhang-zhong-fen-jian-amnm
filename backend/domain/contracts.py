from typing import Annotated,Literal

from pydantic import BaseModel,ConfigDict,Field


class Body(BaseModel):
    model_config=ConfigDict(extra="forbid",str_strip_whitespace=True,allow_inf_nan=False)


class Probe(Body):
    at_mm:int=Field(ge=0,le=4000)
    drag:float=Field(ge=0,le=1)
    torn_ratio:float=Field(ge=0,le=1)


class Ticket(Body):
    probe_id:int=Field(ge=1)
    requested:int=Field(ge=1,le=300)


Serial=Annotated[str,Field(pattern=r"^[A-Z0-9-]{3,25}$")]


class BagCount(Body):
    mode:Literal["spot","full"]
    seen:list[Serial]=Field(max_length=80)


class CleanSign(Body):
    picked_segments:int=Field(ge=1,le=300)

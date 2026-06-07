def generate_executive_summary(

    startup_analysis,

    opportunity,

    novelty,

    risk_analysis,

    innovation_opportunity

):

    return f"""

This idea belongs to the
{startup_analysis['domain']} domain.

The startup opportunity score is
{opportunity['startup_score']}%.

Novelty score is
{novelty['novelty_score']}%.

Risk level is
{risk_analysis['risk_level']}.

Innovation opportunity is
{innovation_opportunity['opportunity_level']}.

Overall, this idea shows
strong commercialization potential.

"""
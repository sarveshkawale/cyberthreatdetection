from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

def create_model():
    model = DiscreteBayesianNetwork([
        ('FailedLogin', 'Attack'),
        ('HighTraffic', 'Attack'),
        ('SuspiciousIP', 'Attack')
    ])

    cpd_failed = TabularCPD('FailedLogin', 2, [[0.7], [0.3]])
    cpd_traffic = TabularCPD('HighTraffic', 2, [[0.6], [0.4]])
    cpd_ip = TabularCPD('SuspiciousIP', 2, [[0.8], [0.2]])

    cpd_attack = TabularCPD(
        'Attack', 2,
        values=[
            [0.95, 0.7, 0.6, 0.2, 0.8, 0.4, 0.3, 0.05],
            [0.05, 0.3, 0.4, 0.8, 0.2, 0.6, 0.7, 0.95]
        ],
        evidence=['FailedLogin', 'HighTraffic', 'SuspiciousIP'],
        evidence_card=[2, 2, 2]
    )

    model.add_cpds(cpd_failed, cpd_traffic, cpd_ip, cpd_attack)
    return model

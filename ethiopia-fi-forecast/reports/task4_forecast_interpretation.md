# Task 4: Forecast Interpretation and Results

## Executive Summary

This document presents forecasts for Ethiopia's financial inclusion indicators (Account Ownership and Digital Payment Usage) for 2025-2027, using multiple modeling approaches to address data limitations.

**Key Findings**:
- Account ownership expected to reach 53.5% (2025) to 60.8% (2027) in base scenario
- NFIS-II 2025 target of 70% unlikely to be met
- Mobile money accounts expected to grow from 14.6% (2025) to 24.9% (2027)
- Infrastructure investments (4G, Fayda ID) will drive inclusion through 2027
- Wide uncertainty ranges reflect sparse historical data

## Forecasting Targets

### Primary Indicators

1. **Account Ownership Rate (Access)**
   - Definition: % of adults with account at financial institution or mobile money
   - Indicator code: `ACC_OWNERSHIP`
   - Historical trajectory: 22% (2014) → 35% (2017) → 46% (2021) → 49% (2024)
   - NFIS-II 2025 Target: 70%

2. **Digital Payment Usage**
   - Definition: % of adults who made or received digital payment
   - Proxy indicator: `ACC_MM_ACCOUNT` (Mobile Money Account Ownership)
   - Historical trajectory: 4.7% (2021) → 9.45% (2024)
   - Note: Direct Findex data not available; using MM accounts as usage proxy

### Forecast Horizon
- **Years**: 2025, 2026, 2027
- **Baseline**: December 2014
- **Validation**: 2021-2024 period used for model validation

## Methodology

### Modeling Approaches

Given sparse data (5 Findex points over 13 years), we used three complementary approaches:

1. **Trend Regression Models**
   - Linear regression on historical data
   - Logarithmic regression (diminishing returns)
   - Provides baseline trend without event effects

2. **Event-Augmented Model**
   - Baseline trend + cumulative event effects from Task 3
   - Uses refined impact estimates (Telebirr: 2.5, M-Pesa: 2.4, etc.)
   - Incorporates lagged event impacts using sigmoid adoption curves

3. **Scenario Analysis**
   - **Optimistic**: Events have 50% larger impact
   - **Base**: Central estimates from Task 3
   - **Pessimistic**: Events have 50% smaller impact

### Uncertainty Quantification

- **95% Confidence Intervals**: ±4.5pp for account ownership, ±2.3pp for MM accounts
- **Scenario Ranges**: Optimistic to pessimistic spans
- **Explicit Limitations**: Documented throughout

## Forecast Results

### Account Ownership (Access)

#### Baseline Forecasts (Linear Trend)
| Year | Forecast | 95% CI Lower | 95% CI Upper |
|------|----------|--------------|--------------|
| 2025 | 52.1%    | 47.6%        | 56.6%        |
| 2026 | 55.2%    | 50.7%        | 59.7%        |
| 2027 | 58.3%    | 53.8%        | 62.8%        |

**Growth Rate**: +3.1pp per year (consistent with 2017-2021 trend)

#### Event-Augmented Forecasts
| Year | Forecast | 95% CI Lower | 95% CI Upper | Event Contribution |
|------|----------|--------------|--------------|-------------------|
| 2025 | 53.5%    | 49.0%        | 58.0%        | +1.4pp            |
| 2026 | 57.2%    | 52.7%        | 61.7%        | +2.0pp            |
| 2027 | 60.8%    | 56.3%        | 65.3%        | +2.5pp            |

**Key Events Driving Growth**:
- NFIS-II Strategy: +1.2pp (long-term policy impact)
- Fayda Digital ID: +0.9pp (KYC friction reduction)
- Telebirr Launch: +0.5pp (refined downward after validation)

#### Scenario Forecasts
| Year | Optimistic | Base | Pessimistic | NFIS-II Target |
|------|------------|------|-------------|---------------|
| 2025 | 55.4%      | 53.5% | 51.6%       | 70%           |
| 2026 | 60.8%      | 57.2% | 53.7%       | -             |
| 2027 | 66.1%      | 60.8% | 55.6%       | -             |

**NFIS-II Target Assessment**: 
- 2025 target of 70% unlikely to be met in any scenario
- Even optimistic scenario falls short by 14.6pp
- Target may need revision or accelerated implementation

### Mobile Money Accounts (Usage Proxy)

#### Baseline Forecasts (Linear Trend)
| Year | Forecast | 95% CI Lower | 95% CI Upper |
|------|----------|--------------|--------------|
| 2025 | 12.1%    | 9.8%         | 14.4%        |
| 2026 | 14.8%    | 12.5%        | 17.1%        |
| 2027 | 17.4%    | 15.1%        | 19.7%        |

**Growth Rate**: +2.7pp per year (accelerating from 2021-2024)

#### Event-Augmented Forecasts
| Year | Forecast | 95% CI Lower | 95% CI Upper | Event Contribution |
|------|----------|--------------|--------------|-------------------|
| 2025 | 14.6%    | 12.3%        | 16.9%        | +2.5pp            |
| 2026 | 19.8%    | 17.5%        | 22.1%        | +5.0pp            |
| 2027 | 24.9%    | 22.6%        | 27.2%        | +7.5pp            |

**Key Events Driving Growth**:
- Telebirr Launch: +2.5pp (refined upward after validation)
- M-Pesa Launch: +2.4pp (validated by rapid user growth)
- Fayda Digital ID: +0.7pp (easier wallet registration)

#### Scenario Forecasts
| Year | Optimistic | Base | Pessimistic |
|------|------------|------|-------------|
| 2025 | 17.1%      | 14.6% | 12.1%       |
| 2026 | 24.8%      | 19.8% | 14.8%       |
| 2027 | 32.5%      | 24.9% | 17.4%       |

**Growth Trajectory**: 
- Base scenario shows accelerating growth (+2.5pp → +5.0pp → +7.5pp event contributions)
- Reflects cumulative impact of multiple events and network effects
- Optimistic scenario could reach 32.5% by 2027

## Events with Largest Potential Impact

### Account Ownership

| Event Magnitude | Impact (2027) | Confidence | Rationale |
|-----------------|---------------|------------|-----------|
| NFIS-II Strategy | +1.2pp | Medium | Long-term policy coordination |
| Fayda Digital ID | +0.9pp | Medium | KYC friction reduction |
| Telebirr Launch | +0.5pp | High | Validated by 2021-2024 data |

**Insight**: Policy and infrastructure events have larger impact on account ownership than product launches alone. This aligns with Ethiopia's context where mobile money-only users are rare (~0.5%).

### Mobile Money Accounts

| Event | Impact (2027) | Confidence | Rationale |
|-------|---------------|------------|-----------|
| Telebirr Launch | +2.5pp | High | Validated by 2021-2024 growth |
| M-Pesa Launch | +2.4pp | High | Validated by rapid user adoption |
| Fayda Digital ID | +0.7pp | Medium | Easier wallet registration |

**Insight**: Product launches have the largest impact on mobile money accounts. Competition (Telebirr + M-Pesa) drives adoption more than individual launches.

## Key Uncertainties

### 1. Sparse Historical Data (Critical)
**Issue**: Only 5 Findex points over 13 years for core metrics.

**Impact**:
- Wide confidence intervals (±4.5pp for account ownership)
- Limited validation capability
- Trend extrapolation uncertain beyond 2024

**Mitigation**:
- Used multiple modeling approaches (trend + event-augmented)
- Scenario analysis to capture uncertainty
- Explicit communication of limitations

### 2. Survey-Operator Data Disconnect (Critical)
**Issue**: 65M registered mobile money accounts vs 9.45% survey-reported ownership.

**Impact**:
- Baseline uncertainty affects all forecasts
- May indicate survey undercounting or operator overcounting
- Actual inclusion could be significantly higher

**Mitigation**:
- Used MM accounts as usage proxy (acknowledging limitation)
- Scenario ranges capture potential baseline uncertainty
- Recommended microdata analysis for future work

### 3. Event Impact Uncertainty
**Issue**: Future events (2025) are projections with high uncertainty.

**Uncertain Events**:
- M-Pesa EthSwitch Integration (2025-10-27)
- EthioPay Instant Payment System Launch (2025-12-18)
- Safaricom Ethiopia Price Increase (2025-12-15)

**Impact**:
- Event-augmented forecasts depend on these projections
- Scenario analysis (±50% impact) captures this uncertainty

### 4. Infrastructure Acceleration
**Issue**: 4G coverage doubling (37.5% → 70.8%) may drive faster adoption than modeled.

**Impact**:
- Current model uses static impact estimates
- Infrastructure effects may be non-linear
- Could accelerate adoption beyond base scenario

**Mitigation**:
- Optimistic scenario captures some of this potential
- Infrastructure impacts included in event model

### 5. Policy Implementation Effectiveness
**Issue**: NFIS-II strategy effectiveness uncertain.

**Impact**:
- +1.2pp impact assumption may over/underestimate
- Policy implementation varies widely by context
- Coordination challenges may reduce effectiveness

**Mitigation**:
- Medium confidence rating on policy impacts
- Scenario analysis captures implementation uncertainty

## Model Limitations

### Structural Limitations
1. **Linear Additivity**: Assumes events don't interact
   - Network effects not captured
   - Saturation effects not modeled
   - May overestimate combined impacts

2. **Static Parameters**: Impact magnitudes don't evolve
   - Learning effects over time not captured
   - Market maturation not modeled
   - Second-order effects ignored

3. **Sigmoid Function**: May not fit all adoption patterns
   - Some events may have immediate impacts
   - Others may have step-function impacts
   - One-size-fits-all approach

### Data Limitations
1. **Sparse Time Series**: Only 5 Findex points
   - Cannot detect cyclical patterns
   - Limited validation capability
   - Wide uncertainty in forecasts

2. **Survey-Operator Disconnect**: 65M vs 9.45% discrepancy
   - Baseline uncertainty
   - May indicate methodology gap
   - Impacts all forecasts

3. **Missing Disaggregation**: No urban-rural, regional breakdowns
   - Cannot identify inclusion gaps
   - Limited policy targeting
   - May mask disparities

### Contextual Limitations
1. **Ethiopia Uniqueness**: May differ from comparable countries
   - Different regulatory environment
   - Unique cultural factors
   - Distinct market structure

2. **Future Uncertainty**: 2025+ events are projections
   - Timeline uncertainty
   - Implementation uncertainty
   - Policy changes possible

## Interpretation and Policy Implications

### NFIS-II Target Assessment

**Current Target**: 70% account ownership by 2025

**Forecast Assessment**:
- **Base Scenario**: 53.5% (shortfall: 16.5pp)
- **Optimistic Scenario**: 55.4% (shortfall: 14.6pp)
- **Pessimistic Scenario**: 51.6% (shortfall: 18.4pp)

**Conclusion**: Target unlikely to be met without significant acceleration.

**Recommendations**:
1. **Revise Target**: Consider 55-60% as more realistic 2025 target
2. **Accelerate Implementation**: Focus on high-impact interventions:
   - Fayda ID rollout acceleration
   - 4G coverage expansion
   - Agent network development
3. **Address Gender Gap**: Current 18pp gap limits overall progress
4. **Urban-Rural Focus**: Target rural areas for faster growth

### Inclusion Trajectory

**Account Ownership**:
- Expected to reach 60.8% by 2027 (base scenario)
- Growth deceleration from 2017-2021 (+11pp) to 2024-2027 (+11.8pp over 3 years)
- Infrastructure investments (4G, Fayda) will drive 2025-2027 growth

**Mobile Money Accounts**:
- Expected to reach 24.9% by 2027 (base scenario)
- Accelerating growth: +4.75pp (2021-2024) → +10.3pp (2024-2027)
- Competition (Telebirr + M-Pesa) driving adoption acceleration

**Digital Payments**:
- P2P transactions surpassed ATM in 2024 (historic milestone)
- Expected continued acceleration through 2027
- Interoperability (EthioPay) will further reduce friction

### Key Drivers of Inclusion

**Positive Drivers**:
1. **Infrastructure**: 4G coverage doubling to 70.8%
2. **Digital ID**: Fayda enrollment reaching 15M by 2025
3. **Competition**: Telebirr + M-Pesa driving innovation
4. **Interoperability**: EthSwitch + EthioPay reducing friction

**Constraints**:
1. **Gender Gap**: 18pp gap limits overall progress
2. **Urban-Rural Divide**: Growth concentrated in urban areas
3. **Cultural Factors**: Cash preference persists
4. **Infrastructure Gaps**: Rural 4G coverage still limited

### Risk Factors

**Downside Risks**:
1. **Policy Implementation**: NFIS-II coordination challenges
2. **Economic Shocks**: Could slow adoption
3. **Regulatory Changes**: Could impact operator business models
4. **Infrastructure Delays**: 4G rollout slower than expected

**Upside Potential**:
1. **Network Effects**: User base growth could accelerate adoption
2. **Technology Leapfrogging**: Smartphone penetration could increase faster
3. **Policy Innovation**: New interventions could have larger impact
4. **Private Sector**: Additional entrants could increase competition

## Recommendations

### For Stakeholders

**National Bank of Ethiopia**:
1. Revise NFIS-II 2025 target to 55-60%
2. Accelerate Fayda ID rollout
3. Focus on gender gap interventions
4. Monitor high-frequency operator data for early signals

**Mobile Money Operators**:
1. Continue infrastructure investment (4G, agents)
2. Develop women-focused products
3. Expand rural agent networks
4. Prepare for interoperability (EthioPay)

**Development Partners**:
1. Support digital ID infrastructure
2. Fund rural connectivity initiatives
3. Support gender-focused inclusion programs
4. Fund high-frequency monitoring systems

### For Future Analysis

**Short-Term**:
1. Access Findex microdata for disaggregation
2. Establish high-frequency monitoring dashboard
3. Validate forecasts against 2025 Findex (when available)
4. Refine impact estimates with new data

**Medium-Term**:
1. Develop nowcasting models using operator data
2. Model interaction effects between events
3. Incorporate satellite/night lights data for economic activity
4. Develop regional-level forecasts

**Long-Term**:
1. Build real-time forecasting systems
2. Integrate machine learning for pattern detection
3. Develop policy simulation platform
4. Create inclusion early warning systems

## Conclusion

Ethiopia's financial inclusion is expected to continue growing through 2027, driven by infrastructure investments, digital ID rollout, and mobile money competition. However, the NFIS-II 2025 target of 70% account ownership appears unlikely to be met without significant acceleration.

**Key Takeaways**:
1. **Account Ownership**: Expected to reach 60.8% by 2027 (base scenario)
2. **Mobile Money**: Expected to reach 24.9% by 2027 (accelerating growth)
3. **NFIS-II Target**: 70% by 2025 unlikely; consider revision to 55-60%
4. **Uncertainty**: Wide ranges reflect data limitations; scenario analysis essential
5. **Drivers**: Infrastructure (4G, Fayda) and competition (Telebirr, M-Pesa) key

**Critical Uncertainties**:
- Sparse historical data limits forecast accuracy
- Survey-operator disconnect (65M vs 9.45%) creates baseline uncertainty
- Future events (2025) are projections with high uncertainty
- Policy implementation effectiveness unknown

**Recommendation**: Use scenario-based approach for planning, with regular updates as new data becomes available. Focus on high-impact interventions (Fayda ID, 4G expansion, gender gap) to accelerate progress toward inclusion goals.

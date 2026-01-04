import { Card, CardContent, Typography, Box } from '@mui/material';

interface MetricCardProps {
  title: string;
  value: string | number;
  unit?: string;
  icon?: React.ReactNode;
  color?: string;
  subtitle?: string;
}

export default function MetricCard({ title, value, unit, icon, color = 'primary.main', subtitle }: MetricCardProps) {
  return (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Box display="flex" justifyContent="space-between" alignItems="flex-start" mb={2}>
          <Typography variant="subtitle2" color="text.secondary">
            {title}
          </Typography>
          {icon && (
            <Box sx={{ color: color }}>
              {icon}
            </Box>
          )}
        </Box>
        <Typography variant="h4" component="div" fontWeight="bold">
          {value} {unit && <Typography component="span" variant="h6" color="text.secondary">{unit}</Typography>}
        </Typography>
        {subtitle && (
          <Typography variant="caption" color="text.secondary" mt={1}>
            {subtitle}
          </Typography>
        )}
      </CardContent>
    </Card>
  );
}

'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_plot_area.py                                    :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/12 19:33:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/12 19:58:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_plot_area():
    input_length = int(input("Enter length: "))
    input_width = int(input("Enter width: "))

    area = input_length * input_width
    print(f"Plot area: {area}")
